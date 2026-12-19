import struct

def verify_checksum(data: bytes) -> bool:
    if len(data) != 64:
        return False
    stored_checksum = struct.unpack('<H', data[0x3E:0x40])[0]
    acc = 0
    for i in range(0, 62, 2):
        w = struct.unpack('<H', data[i:i+2])[0]
        acc += w
        acc = (acc & 0xFFFF) + (acc >> 16)
    acc &= 0xFFFF
    return acc == stored_checksum

def generate(values: dict, template: bytes | None = None) -> bytes:
    lead_char = values.get('lead_char', 0)
    party2 = values.get('party2', 0)
    party3 = values.get('party3', 0)
    gold = values.get('gold', 0)
    chapter = values.get('chapter', 0)

    if template is not None and len(template) == 64:
        data = bytearray(template)
    else:
        data = bytearray(64)

    data[0] = lead_char & 0xFF
    data[1] = party2 & 0xFF
    data[2] = party3 & 0xFF
    data[3] = gold & 0xFF
    data[4] = (gold >> 8) & 0xFF
    data[5] = (gold >> 16) & 0xFF
    data[6] = chapter & 0xFF

    # Compute carry-folded 16-bit checksum over u16le words in bytes 0..61
    acc = 0
    for i in range(0, 62, 2):
        w = struct.unpack('<H', bytes(data[i:i+2]))[0]
        acc += w
        acc = (acc & 0xFFFF) + (acc >> 16)
    acc &= 0xFFFF

    data[0x3E] = acc & 0xFF
    data[0x3F] = (acc >> 8) & 0xFF

    return bytes(data)

def parse(data: bytes) -> dict:
    if len(data) != 64:
        raise ValueError("Invalid data length, expected 64 bytes")

    lead_char = data[0]
    party2 = data[1]
    party3 = data[2]
    gold = data[3] | (data[4] << 8) | (data[5] << 16)
    chapter = data[6]

    return {
        'lead_char': lead_char,
        'party2': party2,
        'party3': party3,
        'gold': gold,
        'chapter': chapter
    }