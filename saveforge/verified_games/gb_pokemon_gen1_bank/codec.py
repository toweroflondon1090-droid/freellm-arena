import struct
import sys

def verify_checksum(data: bytes) -> bool:
    if len(data) != 64:
        return False
    # Checksum is at byte 63, which is the 8-bit complemented sum of bytes 0..62
    s = sum(data[0:63]) & 0xFF
    expected_checksum = (~s) & 0xFF
    return data[63] == expected_checksum

def generate(values: dict, template: bytes | None = None) -> bytes:
    if template is not None:
        buf = bytearray(template)
        if len(buf) != 64:
            raise ValueError("Template must be 64 bytes")
    else:
        buf = bytearray(64)

    # player_name: bytes 0..6 (7 bytes, padded with 0x50)
    name = str(values.get('player_name', '')).encode('latin1')[:7].ljust(7, b'P')
    for i in range(7):
        buf[i] = name[i]

    # badges: byte 7
    badges = int(values.get('badges', 0)) & 0xFF
    buf[7] = badges

    # money: bytes 8..10 (BCD packed 6 digits)
    money = int(values.get('money', 0))
    if money > 999999: money = 999999
    if money < 0: money = 0
    bcd_str = f"{money:06d}"
    for i in range(3):
        buf[8 + i] = int(bcd_str[2*i]) * 16 + int(bcd_str[2*i + 1])

    # pokedex_mask: bytes 11..14 (u4le)
    pokedex_mask = int(values.get('pokedex_mask', 0)) & 0xFFFFFFFF
    buf[11:15] = struct.pack('<I', pokedex_mask)

    # Recalculate checksum
    s = sum(buf[0:63]) & 0xFF
    buf[63] = (~s) & 0xFF

    return bytes(buf)

def parse(data: bytes) -> dict:
    if len(data) != 64:
        raise ValueError("Invalid data length")

    # player_name
    name_bytes = data[0:7]
    name = name_bytes.decode('latin1').rstrip('\x50')

    # badges
    badges = data[7]

    # money
    b0, b1, b2 = data[8], data[9], data[10]
    bcd_str = f"{(b0 >> 4):01d}{(b0 & 0xF):01d}{(b1 >> 4):01d}{(b1 & 0xF):01d}{(b2 >> 4):01d}{(b2 & 0xF):01d}"
    money = int(bcd_str)

    # pokedex_mask
    pokedex_mask = struct.unpack('<I', data[11:15])[0]

    return {
        'player_name': name,
        'badges': badges,
        'money': money,
        'pokedex_mask': pokedex_mask
    }
