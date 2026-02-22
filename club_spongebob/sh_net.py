import threading
import struct

def take(n, lis): return lis[n:], lis[:n]


class Net:
    channel_ids = {}
    channel_count = 0

    listeners = {}

    lock = threading.Lock()

    def __init__(self, socket):
        self.socket = socket

        self.counter = 0
        self.ack_callbacks = {}

        self.outgoing = b""
        self.incoming = b""

        self.thread = threading.Thread(target=Net.connection_loop, args=(self,))
        self.thread.daemon = True
        self.thread.start()
        

    #def start(self):
    #   Net.lock.acquire()

    def send(self, channel, ack_callback=None):
        channel_id = Net.channel_ids[channel]

        want_ack = False
        if ack_callback is not None:
            self.ack_callbacks[self.counter] = ack_callback
            want_ack = True



        header = channel_id.to_bytes() + want_ack.to_bytes() + struct.pack("!I", self.counter)
        self.socket.sendall(header + self.outgoing)

        self.counter += 1
        self.outgoing = b""

        #Net.lock.release()

    #def send_and_block_until_ack(self, channel):
    #    self.send(channel, want_ack=True)

    #    while not self.acked: pass
    #    self.acked = False

    def clear_send(self):
        self.outgoing = b""
    
    def clear_receive(self):
        self.incoming = b""

    @staticmethod
    def add_channel(name):
        assert name not in Net.channel_ids
        assert Net.channel_count < 255

        Net.channel_ids[name] = Net.channel_count
        Net.channel_count += 1

    @staticmethod
    def add_listener(channel, callback):
        channel_id = Net.channel_ids[channel]

        if channel_id not in Net.listeners:
            Net.listeners[channel_id] = []

        Net.listeners[channel_id].append(callback)

    @staticmethod
    def connection_loop(net):
        while True:
            msg = net.socket.recv(1024)
            if not msg: continue

            channel_id = msg[0]
            want_ack = bool(msg[1])
            message_id = struct.unpack("!I", msg[2:2+4])[0]

            # NOTE: intentionally error here?
            if channel_id not in Net.listeners: continue

            net.incoming = msg[2+4:]


            #Net.lock.acquire()
            for callback in Net.listeners[channel_id]: callback(net)
            #Net.lock.release()

            if want_ack:
                net.write_u32(message_id)
                net.send("ack")



    def write_u8(self, u8): self.outgoing += struct.pack("B", u8)
    def write_u16(self, u16): self.outgoing += struct.pack("!H", u16)
    def write_u32(self, u32): self.outgoing += struct.pack("!I", u32)
    def write_u64(self, u64): self.outgoing += struct.pack("!Q", u64)

    def write_s8(self, s8): self.outgoing += struct.pack("b", s8)
    def write_s16(self, s16): self.outgoing += struct.pack("!h", s16)
    def write_s32(self, s32): self.outgoing += struct.pack("!i", s32)
    def write_s64(self, s64): self.outgoing += struct.pack("!q", s64)

    def write_bool(self, boolean): self.outgoing += struct.pack("?", boolean)

    def write_float(self, f): self.outgoing += struct.pack("!f", f)
    def write_double(self, double): self.outgoing += struct.pack("!d", double)
 
    def write_bytestr(self, bytestr):
        assert len(bytestr) <= 255

        self.outgoing += len(bytestr).to_bytes()
        self.outgoing += bytestr

    def write_string_utf8(self, string):
        string_bytes = string.encode("utf-8")

        assert len(string_bytes) <= 255

        self.outgoing += len(string_bytes).to_bytes()
        self.outgoing += string_bytes
   
    def write_point(self, point):
        self.write_float(point[0])
        self.write_float(point[1])



    def read_u8(self):
        self.incoming, data = take(1, self.incoming)
        return struct.unpack("B", data)[0]

    def read_u16(self):
        self.incoming, data = take(2, self.incoming)
        return struct.unpack("!H", data)[0]

    def read_u32(self):
        self.incoming, data = take(4, self.incoming)
        return struct.unpack("!I", data)[0]

    def read_u64(self):
        self.incoming, data = take(8, self.incoming)
        return struct.unpack("!Q", data)[0]


    def read_s8(self):
        self.incoming, data = take(1, self.incoming)
        return struct.unpack("b", data)[0]

    def read_s16(self):
        self.incoming, data = take(2, self.incoming)
        return struct.unpack("!h", data)[0]

    def read_s32(self):
        self.incoming, data = take(4, self.incoming)
        return struct.unpack("!i", data)[0]

    def read_s64(self):
        self.incoming, data = take(8, self.incoming)
        return struct.unpack("!q", data)[0]

    def read_float(self):
        self.incoming, data = take(4, self.incoming)
        return struct.unpack("!f", data)[0]

    def read_double(self):
        self.incoming, data = take(8, self.incoming)
        return struct.unpack("!d", data)[0]

    def read_bool(self):
        self.incoming, data = take(1, self.incoming)
        return struct.unpack("?", data)[0]

    def read_bytestr(self):
        self.incoming, le = take(1, self.incoming)
        le = le[0]

        self.incoming, bytestr = take(le, self.incoming)

        return bytestr

    def read_string_utf8(self):
        self.incoming, le = take(1, self.incoming)
        le = le[0]

        self.incoming, string_bytes = take(le, self.incoming)
        string = string_bytes.decode("utf-8")

        return string

    def read_point(self):
        return (self.read_float(), self.read_float())




Net.add_channel("ack")

Net.add_channel("net_ready")
Net.add_channel("login")
Net.add_channel("signup")

Net.add_channel("add_player")
Net.add_channel("player_move")
Net.add_channel("chat_message")


def cb_ack(net):
    acked_message_id = net.read_u32()

    if acked_message_id not in net.ack_callbacks: return

    net.ack_callbacks[acked_message_id](net)
    del net.ack_callbacks[acked_message_id]

Net.add_listener("ack", cb_ack)

