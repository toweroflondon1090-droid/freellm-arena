meta:
  id: n64_oot_sram_header
  title: Zelda: Ocarina of Time (N64 SRAM 64-byte Block)
  platform: N64
  mode: from_scratch
  default_filename: oot_sram.bin
  has_checksum: true
  description: 64-byte big-endian block. 0x00..0x05: ASCII magic 'ZELDAZ'. 0x06..0x0D: player_name (8 bytes ASCII, null-padded). 0x0E (u2be): max_health (48..320). 0x10 (u2be): health (0..320). 0x12 (u2be): rupees (0..500). 0x14..0x17 (u4be): quest_bits (0..4294967295). 0x3E (u2be): 16-bit sum of big-endian u16 words over bytes 0..61 (& 0xFFFF).
seq:
  - id: magic
    size: 6
    type: bstr
    contents: [0x5A, 0x45, 0x4C, 0x44, 0x41, 0x5A]
  - id: player_name
    size: 8
    type: bstr
  - id: max_health
    size: 2
    type: u2
    encoding: BE
  - id: health
    size: 2
    type: u2
    encoding: BE
  - id: rupees
    size: 2
    type: u2
    encoding: BE
  - id: quest_bits
    size: 4
    type: u4
    encoding: BE
  - id: padding
    size: 46
    type: bstr
  - id: checksum
    size: 2
    type: u2
    encoding: BE