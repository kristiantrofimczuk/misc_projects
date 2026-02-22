import struct

#TYPE_U8 = 1
#TYPE_U16 = 2
#TYPE_U32 = 3
#TYPE_U64 = 4
#
#TYPE_S8 = 5
#TYPE_S16 = 6
#TYPE_S32 = 7
#TYPE_S64 = 8
#
#TYPE_BOOL = 9
#TYPE_BYTESTR = 10
#TYPE_STRING = 11


#################
# Serialization #
#################

def serial_u8(u8):
    assert u8 < 256
    #return TYPE_U8.to_bytes() + struct.pack("B", u8)
    return struct.pack("B", u8)

def serial_u16(u16):
    assert u16 < 2**16
    #return TYPE_U16.to_bytes() + struct.pack("!H", u16)
    return struct.pack("!H", u16)

def serial_u32(u32):
    assert u32 < 2**32
    #return TYPE_U32.to_bytes() + struct.pack("!I", u32)
    return struct.pack("!I", u32)

def serial_u64(u64):
    assert u64 < 2**64
    #return TYPE_U64.to_bytes() + struct.pack("!Q", u64)
    return struct.pack("!Q", u64)


def serial_s8(s8):
    assert s8 >= -128 and s8 <= 127
    #return TYPE_S8.to_bytes() + struct.pack("b", s8)
    return struct.pack("b", s8)

def serial_s16(s16):
    assert s16 >= -(2**15) and s16 <= 2**15 - 1
    #return TYPE_S16.to_bytes() + struct.pack("!h", s16)
    return struct.pack("!h", s16)

def serial_s32(s32):
    assert s32 >= -(2**31) and s32 <= 2**31 - 1
    #return TYPE_S32.to_bytes() + struct.pack("!i", s32)
    return struct.pack("!i", s32)

def serial_s64(s64):
    assert s64 >= -(2**63) and s64 <= 2**63 - 1
    #return TYPE_S64.to_bytes() + struct.pack("!q", s64)
    return struct.pack("!q", s64)


def serial_bool(boolean):
    #return TYPE_BOOL.to_bytes() + struct.pack("?", boolean)
    return struct.pack("?", boolean)

def serial_bytestr(bytestr):
    assert len(bytstr) < 256
    #return TYPE_BYTESTR.to_bytes() + len(bytestr).to_bytes() + bytestr
    return len(bytestr).to_bytes() + bytestr

def serial_string_utf8(string):
    string_bytes = string.encode("utf-8")
    assert len(string_bytes) < 256
    #return TYPE_STRING.to_bytes() + len(string_bytes) + string_bytes
    return len(string_bytes) + string_bytes


###################
# Deserialization #
###################

def deserial_u8(msg):
    return struct.unpack("B", msg)[0]

def deserial_u16(msg):
    return struct.unpack("!H", msg)[0]

def deserial_u32(msg):
    return struct.unpack("!I", msg)[0]

def deserial_u64(msg):
    return struct.unpack("!Q", msg)[0]


def deserial_s8(msg):
    return struct.unpack("b", msg)[0]

def deserial_s16(msg):
    return struct.unpack("!h", msg)[0]

def deserial_s32(msg):
    return struct.unpack("!i", msg)[0]

def deserial_s64(msg):
    return struct.unpack("!q", msg)[0]


def deserial_bool(msg):
    return struct.unpack("?", msg)[0]


def deserial_bytesr(msg):
    le = msg[0]

