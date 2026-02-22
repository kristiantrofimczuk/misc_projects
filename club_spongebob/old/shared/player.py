import struct


class Player:
    def __init__(self, username, pos):
        self.username = username
        self.pos = pos

def pos_to_bytes(pos):
    return struct.pack("bb", pos[0], pos[1])

def bytes_to_pos(byt):
    return struct.unpack("bb", byt)
