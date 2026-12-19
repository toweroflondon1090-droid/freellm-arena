meta:
  id: 'ps3_apollo_rolling_hash'
  title: 'PS3 Apollo-Style Custom Rolling Hash Save'
  namespace: 'local'
seq:
  - id: magic
    size: 4
    read: content
    type: u4
    assert: magic.value == 0x4C4F5041 # 'APOL' LE
  - id: hero_name
    size: 12
    read: content
    type: bytes
  - id: xp
    size: 4
    type: u4
    endianness: le
  - id: chapter
    size: 1
    type: u1
  - id: ng_plus
    size: 1
    type: u1
  - id: reserved
    size: 37
    type: u1
  - id: checksum
    size: 4
    type: u4
    endianness: le