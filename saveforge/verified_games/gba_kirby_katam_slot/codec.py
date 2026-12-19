import struct

def verify_checksum(data: bytes) -> bool:
    if len(data) != 64:
        return False
    if data[0:4] != b'KATM':
        return False
    crc = 0xFFFF
    for byte in data[0:62]:
        crc ^= byte << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    stored_crc = struct.unpack_from('<H', data, 62)[0]
    return crc == stored_crc

def generate(values: dict, template: bytes | None = None) -> bytes:
    if template is not None and verify_checksum(template):
        data = bytearray(template)
    else:
        data = bytearray(64)
        data[0:4] = b'KATM'

    data[4] = values.get('completion_pct', 0)
    struct.pack_into('<H', data, 5, values.get('mirror_shards', 0))
    struct.pack_into('<H', data, 7, values.get('spray_paints', 0))
    data[9] = values.get('hp', 1)
    data[10] = values.get('lives', 0)

    crc = 0xFFFF
    for byte in data[0:62]:
        crc ^= byte << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    struct.pack_into('<H', data, 62, crc)
    return bytes(data)

def parse(data: bytes) -> dict:
    if not verify_checksum(data):
        raise ValueError("Invalid checksum or data length")
    return {
        'completion_pct': data[4],
        'mirror_shards': struct.unpack_from('<H', data, 5)[0],
        'spray_paints': struct.unpack_from('<H', data, 7)[0],
        'hp': data[9],
        'lives': data[10]
    }