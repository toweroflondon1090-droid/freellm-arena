import struct
import hashlib

def verify_checksum(data: bytes) -> bool:
    if len(data) < 12:
        return False
    body = data[:-8]
    stored_checksum = data[-8:]
    computed_checksum = hashlib.sha256(body).digest()[:8]
    return stored_checksum == computed_checksum

def generate(values: dict, template: bytes | None = None) -> bytes:
    version = values.get('version', 248)
    player_name = values.get('player_name', 'Guest')
    difficulty = values.get('difficulty', 0)
    hp = values.get('hp', 100)
    max_hp = values.get('max_hp', 100)
    coins = values.get('coins', 0)
    
    name_bytes = player_name.encode('utf-8')
    name_len = len(name_bytes)
    
    body = struct.pack('<I', version)
    body += struct.pack('<B', name_len)
    body += name_bytes
    body += struct.pack('<B', difficulty)
    body += struct.pack('<H', hp)
    body += struct.pack('<H', max_hp)
    body += struct.pack('<I', coins)
    
    checksum = hashlib.sha256(body).digest()[:8]
    
    return body + checksum

def parse(data: bytes) -> dict:
    if len(data) < 12:
        raise ValueError("Data too short")
    
    if not verify_checksum(data):
        raise ValueError("Checksum verification failed")
    
    body = data[:-8]
    
    version = struct.unpack('<I', body[0:4])[0]
    name_len = body[4]
    
    name_start = 5
    name_end = name_start + name_len
    player_name = body[name_start:name_end].decode('utf-8')
    
    difficulty = body[name_end]
    hp = struct.unpack('<H', body[name_end+1:name_end+3])[0]
    max_hp = struct.unpack('<H', body[name_end+3:name_end+5])[0]
    coins = struct.unpack('<I', body[name_end+5:name_end+9])[0]
    
    return {
        'version': version,
        'player_name': player_name,
        'difficulty': difficulty,
        'hp': hp,
        'max_hp': max_hp,
        'coins': coins
    }