import struct
import json
import zlib
import hashlib

def verify_checksum(data: bytes) -> bool:
    if len(data) < 14:
        return False
    if data[0:4] != b'SVFG':
        return False
    version = struct.unpack('<H', data[4:6])[0]
    if version != 1:
        return False
    uncompressed_len = struct.unpack('<I', data[6:10])[0]
    stored_crc32 = struct.unpack('<I', data[10:14])[0]
    compressed_data = data[14:]
    try:
        decompressed = zlib.decompress(compressed_data)
        if len(decompressed) != uncompressed_len:
            return False
        calculated_crc32 = zlib.crc32(decompressed) & 0xFFFFFFFF
        if calculated_crc32 != stored_crc32:
            return False
        json.loads(decompressed.decode('utf-8'))
        return True
    except:
        return False

def generate(values: dict, template: bytes | None = None) -> bytes:
    slot_name = values.get('slot_name', 'main')[:20]
    level = max(1, min(99, int(values.get('level', 1))))
    gold = max(0, min(999999, int(values.get('gold', 0))))
    hardcore = bool(values.get('hardcore', False))
    
    json_str = json.dumps({
        'gold': gold,
        'hardcore': hardcore,
        'level': level,
        'slot_name': slot_name
    }, separators=(',', ':'), sort_keys=True)
    
    json_bytes = json_str.encode('utf-8')
    uncompressed_len = len(json_bytes)
    crc32_val = zlib.crc32(json_bytes) & 0xFFFFFFFF
    compressed = zlib.compress(json_bytes)
    
    header = b'SVFG' + struct.pack('<H', 1) + struct.pack('<I', uncompressed_len) + struct.pack('<I', crc32_val)
    
    if template is not None and len(template) >= 14:
        return header + compressed
    return header + compressed

def parse(data: bytes) -> dict:
    if len(data) < 14:
        raise ValueError("Data too short")
    if data[0:4] != b'SVFG':
        raise ValueError("Invalid magic")
    
    version = struct.unpack('<H', data[4:6])[0]
    if version != 1:
        raise ValueError("Invalid version")
    
    uncompressed_len = struct.unpack('<I', data[6:10])[0]
    stored_crc32 = struct.unpack('<I', data[10:14])[0]
    compressed_data = data[14:]
    
    decompressed = zlib.decompress(compressed_data)
    if len(decompressed) != uncompressed_len:
        raise ValueError("Length mismatch")
    
    calculated_crc32 = zlib.crc32(decompressed) & 0xFFFFFFFF
    if calculated_crc32 != stored_crc32:
        raise ValueError("CRC32 mismatch")
    
    json_obj = json.loads(decompressed.decode('utf-8'))
    
    return {
        'slot_name': json_obj['slot_name'],
        'level': json_obj['level'],
        'gold': json_obj['gold'],
        'hardcore': json_obj['hardcore']
    }