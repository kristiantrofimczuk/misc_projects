import sh_logging

import struct
import threading

class NetData:
    def __init__(self):
        self.data_to_send = b""
        self.received_data = b""

    def write_u8(self, u8):
        self.data_to_send += struct.pack("B", u8)

    def write_u16(self, u16):
        self.data_to_send += struct.pack("!H", u16)

    def write_u32(self, u32):
        self.data_to_send += struct.pack("!I", u32)

    def write_u64(self, u64):
        self.data_to_send += struct.pack("!Q", u64)


    def write_s8(self, s8):
        self.data_to_send += struct.pack("b", s8)

    def write_s16(self, s16):
        self.data_to_send += struct.pack("!h", s16)

    def write_s32(self, s32):
        self.data_to_send += struct.pack("!i", s32)

    def write_s64(self, s64):
        self.data_to_send += struct.pack("!q", s64)

    def write_bool(self, boolean):
        self.data_to_send += struct.pack("?", boolean)

    def write_float(self, f):
        self.data_to_send += struct.pack("!f", f)
    
    def write_double(self, double):
        self.data_to_send += struct.pack("!d", double)
 
    def write_bytestr(bytestr):
        assert len(bytestr) <= 255

        self.data_to_send += len(bytestr).to_bytes()
        self.data_to_send += bytestr

    def write_string_utf8(self, string):
        string_bytes = string.encode("utf-8")

        assert len(string_bytes) <= 255

        self.data_to_send += len(string_bytes).to_bytes()
        self.data_to_send += string_bytes
   
    def write_point(self, point):
        self.write_float(point[0])
        self.write_float(point[1])

    #def write_player(self, ply):
    #    self.write_string_utf8(ply.username)
    #    self.write_point(ply.pos)


    def read_u8(self):
        data = self.received_data[:1]
        self.received_data = self.received_data[1:]

        return struct.unpack("B", data)[0]

    def read_u16(self):
        data = self.received_data[:2]
        self.received_data = self.received_data[2:]

        return struct.unpack("!H", data)[0]

    def read_u32(self):
        data = self.received_data[:4]
        self.received_data = self.received_data[4:]

        return struct.unpack("!I", data)[0]

    def read_u64(self):
        data = self.received_data[:8]
        self.received_data = self.received_data[8:]

        return struct.unpack("!Q", data)[0]


    def read_s8(self):
        data = self.received_data[:1]
        self.received_data = self.received_data[1:]

        return struct.unpack("b", data)[0]

    def read_s16(self):
        data = self.received_data[:2]
        self.received_data = self.received_data[2:]

        return struct.unpack("!h", data)[0]

    def read_s32(self):
        data = self.received_data[:4]
        self.received_data = self.received_data[4:]

        return struct.unpack("!i", data)[0]

    def read_s64(self):
        data = self.received_data[:8]
        self.received_data = self.received_data[8:]

        return struct.unpack("!q", data)[0]

    def read_float(self):
        data = self.received_data[:4]
        self.received_data = self.received_data[4:]

        return struct.unpack("!f", data)[0]

    def read_double(self):
        data = self.received_data[:8]
        self.received_data = self.received_data[8:]

        return struct.unpack("!d", data)[0]

    def read_bool(self):
        data = self.received_data[:1]
        self.received_data = self.received_data[1:]

        return struct.unpack("?", data)[0]

    def read_bytestr(self):
        le = self.received_data[0]

        bytestr = self.received_data[1:1+le]
        self.received_data = self.received_data[1+le:]

        return bytestr

    def read_string_utf8(self):
        le = self.received_data[0]

        string_bytes = self.received_data[1:1+le]

        string = string_bytes.decode("utf-8")

        self.received_data = self.received_data[1+le:]

        return string

    def read_point(self):
        return (self.read_float(), self.read_float())

    #def read_player(self):
    #    username = self.read_string_utf8()
    #    pos = self.read_point()

    #    return

    

class Net:
    network_channel_count = 0

    network_channel_ids = {}


    CLIENT = 1
    SERVER = 2

    def __init__(self, socket, side):
        self.socket = socket

        self.side = side

        self.closing = False

        self.data = NetData()

        self.listeners = {}


        self.thread = threading.Thread(target=Net.connection_loop, args=(self,))
        self.thread.daemon = True
        self.thread.start()

    def write_u8(self, u8): self.data.write_u8(u8)
    def write_u16(self, u16): self.data.write_u16(u16)
    def write_u32(self, u32): self.data.write_u32(u32)
    def write_u64(self, u64): self.data.write_u64(u64)

    def write_s8(self, s8): self.data.write_s8(s8)
    def write_s16(self, s16): self.data.write_s16(s16)
    def write_s32(self, s32): self.data.write_s32(s32)
    def write_s64(self, s64): self.data.write_s64(s64)

    def write_bool(self, boolean): self.data.write_bool(boolean)

    def write_float(self, f): self.data.write_float(f)
    def write_double(self, double): self.data.write_double(double)
 
    def write_bytestr(bytestr): self.data.write_bytestr(bytestr)
    def write_string_utf8(self, string): self.data.write_string_utf8(string)
    def write_point(self, point): self.data.write_point(point)


    def read_u8(self): return self.data.read_u8()
    def read_u16(self): return self.data.read_u16()
    def read_u32(self): return self.data.read_u32()
    def read_u64(self): return self.data.read_u64()

    def read_s8(self): return self.data.read_s8()
    def read_s16(self): return self.data.read_s16()
    def read_s32(self): return self.data.read_s32()
    def read_s64(self): return self.data.read_s64()

    def read_float(self): return self.data.read_float()
    def read_double(self): return self.data.read_double()

    def read_bool(self): return self.data.read_bool()

    def read_bytestr(self): return self.data.read_bytestr()
    def read_string_utf8(self): return self.data.read_string_utf8()
    def read_point(self): return self.data.read_point()


    def send(self, channel):
        side_name = {Net.CLIENT: "CLIENT", Net.SERVER: "SERVER"}[self.side]
        sh_logging.log(f"[{side_name}] <{channel}>: {self.data.data_to_send}")

        channel_id = Net.network_channel_ids[channel]
        self.socket.sendall(channel_id.to_bytes() + self.data.data_to_send)

        self.data.data_to_send = b""


    def add_channel_listener(self, channel, callback):
        channel_id = Net.network_channel_ids[channel]

        if channel_id not in self.listeners:
            self.listeners[channel_id] = []

        self.listeners[channel_id].append(callback)


    def stop(self):
        self.closing = True


    @staticmethod
    def connection_loop(net):
        while True:
            if net.closing: return

            recv_msg = net.socket.recv(1024)
            if not recv_msg: continue
            
            channel_id = recv_msg[0]

            if channel_id not in net.listeners: continue

            net.data.received_data = recv_msg[1:]

            for callback in net.listeners[channel_id]:
                callback(net)

            # error if the listener doesn't consume all the data
            assert not net.data.received_data






    @staticmethod
    def add_network_channel(name):
        assert name not in Net.network_channel_ids
        assert Net.network_channel_count < 255

        Net.network_channel_ids[name] = Net.network_channel_count
        Net.network_channel_count += 1


