import struct

import sh_net

class Net(sh_net.Net):
    nets = []

    b_counter = 0
    b_outgoing = b""

    def __init__(self, socket):
        super().__init__(socket)

        Net.nets.append(self)

    # TODO: ack callback stuff
    @staticmethod
    def broadcast(channel, *exclude):
        channel_id = Net.channel_ids[channel]
        want_ack = False

        header = channel_id.to_bytes() + want_ack.to_bytes() + struct.pack("!I", 0)

        for net in Net.nets:
            if net in exclude: continue

            net.socket.sendall(header + Net.b_outgoing)

        Net.b_outgoing = b""

    @staticmethod
    def broadcast_to(channel, *nets):
        channel_id = Net.channel_ids[channel]
        want_ack = False

        header = channel_id.to_bytes() + want_ack.to_bytes() + struct.pack("!I", 0)

        for net in Net.nets:
            if net not in nets: continue
            net.socket.sendall(header + Net.b_outgoing)

        Net.b_outgoing = b""

    @staticmethod
    def b_clear_send():
        Net.b_outgoing = b""

    @staticmethod
    def b_write_u8(u8): Net.b_outgoing += struct.pack("B", u8)
    @staticmethod
    def b_write_u16(u16): Net.b_outgoing += struct.pack("!H", u16)
    @staticmethod
    def b_write_u32(u32): Net.b_outgoing += struct.pack("!I", u32)
    @staticmethod
    def b_write_u64(u64): Net.b_outgoing += struct.pack("!Q", u64)

    @staticmethod
    def b_write_s8(s8): Net.b_outgoing += struct.pack("b", s8)
    @staticmethod
    def b_write_s16(s16): Net.b_outgoing += struct.pack("!h", s16)
    @staticmethod
    def b_write_s32(s32): Net.b_outgoing += struct.pack("!i", s32)
    @staticmethod
    def b_write_s64(s64): Net.b_outgoing += struct.pack("!q", s64)

    @staticmethod
    def b_write_bool(boolean): Net.b_outgoing += struct.pack("?", boolean)
    @staticmethod
    def b_write_float(f): Net.b_outgoing += struct.pack("!f", f)
    @staticmethod
    def b_write_double(double): Net.b_outgoing += struct.pack("!d", double)
 
    @staticmethod
    def b_write_bytestr(bytestr):
        assert len(bytestr) <= 255

        Net.b_outgoing += len(bytestr).to_bytes()
        Net.b_outgoing += bytestr

    @staticmethod
    def b_write_string_utf8(string):
        string_bytes = string.encode("utf-8")

        assert len(string_bytes) <= 255

        Net.b_outgoing += len(string_bytes).to_bytes()
        Net.b_outgoing += string_bytes
   
    @staticmethod
    def b_write_point(point):
        Net.b_write_float(point[0])
        Net.b_write_float(point[1])

