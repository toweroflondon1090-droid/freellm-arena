import struct

def verify_checksum(data: bytes) -> bool:
    if len(data) != 64:
        return False
    checksum = struct.unpack_from('<H', data, 0x3C)[0]
    complement = struct.unpack_from('<H', data, 0x3E)[0]
    if checksum ^ complement != 0xFFFF:
        return False
    calc_sum = 0
    for i in range(30):
        word = struct.unpack_from('<H', data, i * 2)[0]
        calc_sum += word
    return (calc_sum & 0xFFFF) == checksum

def generate(values: dict, template: bytes | None = None) -> bytes:
    if template is not None and len(template) == 64 and verify_checksum(template):
        buf = bytearray(template)
    else:
        buf = bytearray(64)
    
    buf[0x00:0x02] = struct.pack('<H', values.get('energy', 0))
    buf[0x02:0x04] = struct.pack('<H', values.get('max_energy', 99))
    buf[0x04:0x06] = struct.pack('<H', values.get('missiles', 0))
    buf[0x06:0x08] = struct.pack('<H', values.get('super_missiles', 0))
    buf[0x08:0x0A] = struct.pack('<H', values.get('power_bombs', 0))
    buf[0x0A:0x0C] = struct.pack('<H', values.get('items_mask', 0))
    
    calc_sum = 0
    for i in range(30):
        word = struct.unpack_from('<H', buf, i * 2)[0]
        calc_sum += word
    checksum = calc_sum & 0xFFFF
    complement = checksum ^ 0xFFFF
    
    buf[0x3C:0x3E] = struct.pack('<H', checksum)
    buf[0x3E:0x40] = struct.pack('<H', complement)
    
    return bytes(buf)

def parse(data: bytes) -> dict:
    if not verify_checksum(data):
        raise ValueError("Invalid checksum")
    return {
        'energy': struct.unpack_from('<H', data, 0x00)[0],
        'max_energy': struct.unpack_from('<H', data, 0x02)[0],
        'missiles': struct.unpack_from('<H', data, 0x04)[0],
        'super_missiles': struct.unpack_from('<H', data, 0x06)[0],
        'power_bombs': struct.unpack_from('<H', data, 0x08)[0],
        'items_mask': struct.unpack_from('<H', data, 0x0A)[0]
    }