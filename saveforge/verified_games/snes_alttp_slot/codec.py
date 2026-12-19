import struct

def verify_checksum(data: bytes) -> bool:
    if len(data) != 64:
        return False
    # Calculate sum of u16 LE for bytes 0..61
    total = 0
    for i in range(0, 62, 2):
        total += struct.unpack_from('<H', data, i)[0]
    
    # Checksum is at 0x3E (62)
    checksum = struct.unpack_from('<H', data, 62)[0]
    
    # Inverse checksum = (0x5A5A - sum) & 0xFFFF
    expected = (0x5A5A - total) & 0xFFFF
    return checksum == expected

def generate(values: dict, template: bytes | None = None) -> bytes:
    if template is not None and len(template) == 64:
        data = bytearray(template)
    else:
        data = bytearray(64)
    
    # 0x00 (u2le): rupees
    data[0:2] = struct.pack('<H', values.get('rupees', 0))
    # 0x02 (u1): max_hp
    data[2] = values.get('max_hp', 24)
    # 0x03 (u1): cur_hp
    data[3] = values.get('cur_hp', 24)
    # 0x04 (u1): sword
    data[4] = values.get('sword', 0)
    # 0x05 (u1): shield
    data[5] = values.get('shield', 0)
    # 0x06 (u1): armor
    data[6] = values.get('armor', 0)
    # 0x07 (u1): pendants_mask
    data[7] = values.get('pendants_mask', 0)
    # 0x08 (u1): crystals_mask
    data[8] = values.get('crystals_mask', 0)
    
    # Calculate checksum
    total = 0
    for i in range(0, 62, 2):
        total += struct.unpack_from('<H', data, i)[0]
    
    checksum = (0x5A5A - total) & 0xFFFF
    data[62:64] = struct.pack('<H', checksum)
    
    return bytes(data)

def parse(data: bytes) -> dict:
    if len(data) != 64:
        raise ValueError("Invalid data length")
        
    return {
        "rupees": struct.unpack_from('<H', data, 0)[0],
        "max_hp": data[2],
        "cur_hp": data[3],
        "sword": data[4],
        "shield": data[5],
        "armor": data[6],
        "pendants_mask": data[7],
        "crystals_mask": data[8]
    }