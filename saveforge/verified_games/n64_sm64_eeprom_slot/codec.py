import struct

def verify_checksum(data: bytes) -> bool:
    if len(data) != 56:
        return False
    if data[52:54] != b'DA':
        return False
    s = sum(data[:54]) & 0xFFFF
    stored = struct.unpack('>H', data[54:56])[0]
    return s == stored

def generate(values: dict, template: bytes | None = None) -> bytes:
    if template is not None and len(template) == 56 and template[52:54] == b'DA':
        arr = bytearray(template)
    else:
        arr = bytearray(56)
    cap_flags = values.get('cap_flags', 0) & 0x0F
    has_basement_key = 1 if values.get('has_basement_key', False) else 0
    arr[11] = (cap_flags | (has_basement_key << 4)) & 0xFF
    arr[12] = values.get('bob_omb_stars', 0) & 0xFF
    arr[13] = values.get('whomp_stars', 0) & 0xFF
    arr[14] = values.get('jolly_roger_stars', 0) & 0xFF
    arr[37] = values.get('bob_omb_coins', 0) & 0xFF
    arr[52] = 0x44
    arr[53] = 0x41
    s = sum(arr[:54]) & 0xFFFF
    arr[54] = (s >> 8) & 0xFF
    arr[55] = s & 0xFF
    return bytes(arr)

def parse(data: bytes) -> dict:
    if len(data) != 56:
        raise ValueError("Data must be 56 bytes")
    flags = data[11]
    cap_flags = flags & 0x0F
    has_basement_key = bool(flags & 0x10)
    return {
        'cap_flags': cap_flags,
        'has_basement_key': has_basement_key,
        'bob_omb_stars': data[12],
        'whomp_stars': data[13],
        'jolly_roger_stars': data[14],
        'bob_omb_coins': data[37]
    }