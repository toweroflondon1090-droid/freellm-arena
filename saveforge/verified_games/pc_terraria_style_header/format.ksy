meta:
  id: pc_terraria_style_header
  title: Terraria-Style Versioned Player Binary (SHA-256 Footer)
  file-ext: dat
  endian: le
  encoding: utf-8

seq:
  - id: version
    type: u4
    valid: [248]
  - id: name_len
    type: u1
  - id: player_name
    type: str
    size: name_len
  - id: difficulty
    type: u1
    enum: difficulty
  - id: hp
    type: u2
    valid: [1..600]
  - id: max_hp
    type: u2
    valid: [100..600]
  - id: coins
    type: u4
    valid: [0..99999999]
  - id: checksum
    type: u1
    size: 8
    doc: First 8 bytes of SHA-256(body)

enums:
  difficulty:
    0: peaceful
    1: easy
    2: medium
    3: hard

calc:
  checksum: |
    def _calculate()
      body = io.to_slice(0, _io.pos - 8)
      return hashlib.sha256(body).digest()[0:8]
    _calculate()