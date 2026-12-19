import struct
import hashlib

def _rolling_checksum(data: bytes) -> int:
    h = 0xA5A55A5A
    for b in data[:60]:
        h = (((h << 5) | (h >> 27)) & 0xFFFFFFFF) ^ b
        h = (h + 0x9E3779B9) & 0xFFFFFFFF
    return h

def verify_checksum(data: bytes) -> bool:
    if len(data) != 64:
        return False
    if data[0:4] != b'APOL':
        return False
    expected = struct.unpack('<I', data[60:64])[0]
    actual = _rolling_checksum(data)
    return expected == actual

def generate(values: dict, template: bytes | None = None) -> bytes:
    hero_name = values.get('hero_name', 'Ratos')
    xp = values.get('xp', 9999999)
    chapter = values.get('chapter', 2)
    ng_plus = values.get('ng_plus', False)
    
    # Validate/clip xp
    if xp < 0:
        xp = 0
    if xp > 9999999:
        xp = 9999999
        
    # Validate/clip chapter
    if chapter < 1:
        chapter = 1
    if chapter > 20:
        chapter = 20
        
    # Validate hero_name (UTF-8/ASCII, 12 bytes, null-padded)
    hero_bytes = hero_name.encode('utf-8')
    if len(hero_bytes) > 12:
        hero_bytes = hero_bytes[:12]
    hero_padded = hero_bytes.ljust(12, b'\x00')

    # Build buffer (bytes 0..59)
    buf = bytearray(64)
    buf[0:4] = b'APOL'
    buf[4:16] = hero_padded
    struct.pack_into('<I', buf, 16, xp)
    buf[20] = chapter
    buf[21] = 1 if ng_plus else 0
    # bytes 22..59 are zero-filled (default for from_scratch)
    
    if template is not None and len(template) == 64 and verify_checksum(template):
        # Copy untouched bytes from template
        # Fields we write: 0-3, 4-15, 16-19, 20, 21
        # Untouched: 22-59
        for i in range(22, 60):
            buf[i] = template[i]

    checksum = _rolling_checksum(bytes(buf))
    struct.pack_into('<I', buf, 60, checksum)
    return bytes(buf)

def parse(data: bytes) -> dict:
    if not verify_checksum(data):
        raise ValueError("Invalid save data or checksum")
        
    hero_name_bytes = data[4:16]
    # Find null terminator
    null_idx = hero_name_bytes.find(b'\x00')
    if null_idx == -1:
        hero_name = hero_name_bytes.decode('utf-8', errors='replace')
    else:
        hero_name = hero_name_bytes[:null_idx].decode('utf-8', errors='replace')
        
    xp = struct.unpack('<I', data[16:20])[0]
    chapter = data[20]
    ng_plus = bool(data[21])
    
    return {
        "hero_name": hero_name,
        "xp": xp,
        "chapter": chapter,
        "ng_plus": ng_plus
    }