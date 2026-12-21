import struct
import zlib

MAGIC = b'ZELDAZ'
BLOCK_SIZE = 64

def verify_checksum(data: bytes) -> bool:
    if len(data) != BLOCK_SIZE:
        return False
    if data[0:6] != MAGIC:
        return False
    
    # Calculate checksum: 16-bit sum of big-endian u16 words over bytes 0..61
    checksum = 0
    for i in range(0, 62, 2):
        checksum += (data[i] << 8) | data[i+1]
    checksum &= 0xFFFF
    
    stored_checksum = (data[0x3E] << 8) | data[0x3F]
    return checksum == stored_checksum

def generate(values: dict, template: bytes | None = None) -> bytes:
    if template is not None and verify_checksum(template):
        data = bytearray(template)
    else:
        data = bytearray(BLOCK_SIZE)
        data[0:6] = MAGIC
        # Initialize rest to 0

    # player_name (8 bytes ASCII, null-padded)
    name = values.get('player_name', 'LINK')
    name_bytes = name.encode('ascii', errors='ignore')[:8]
    data[6:14] = name_bytes.ljust(8, b'\x00')

    # max_health (u2be)
    max_health = values.get('max_health', 48)
    data[0x0E:0x10] = struct.pack('>H', max_health)

    # health (u2be)
    health = values.get('health', 48)
    data[0x10:0x12] = struct.pack('>H', health)

    # rupees (u2be)
    rupees = values.get('rupees', 0)
    data[0x12:0x14] = struct.pack('>H', rupees)

    # quest_bits (u4be)
    quest_bits = values.get('quest_bits', 0)
    data[0x14:0x18] = struct.pack('>I', quest_bits)

    # Calculate and store checksum
    checksum = 0
    for i in range(0, 62, 2):
        checksum += (data[i] << 8) | data[i+1]
    checksum &= 0xFFFF
    data[0x3E:0x40] = struct.pack('>H', checksum)

    return bytes(data)

def parse(data: bytes) -> dict:
    if not verify_checksum(data):
        raise ValueError("Invalid checksum or data")
    
    player_name = data[6:14].decode('ascii', errors='ignore').rstrip('\x00')
    max_health = struct.unpack('>H', data[0x0E:0x10])[0]
    health = struct.unpack('>H', data[0x10:0x12])[0]
    rupees = struct.unpack('>H', data[0x12:0x14])[0]
    quest_bits = struct.unpack('>I', data[0x14:0x18])[0]
    
    return {
        'player_name': player_name,
        'max_health': max_health,
        'health': health,
        'rupees': rupees,
        'quest_bits': quest_bits
    }