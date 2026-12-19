meta:
  id: gb_pokemon_gen1_bank
  title: Pokemon Red/Blue (GB SRAM 64-byte Bank)
  x-ref: https://www.pokemon.com
  license: CC0-1.0
  endian: le
seq:
- id: player_name
  size: 7
  type: str
  is_binary: false
- id: badges
  size: 1
  type: u1
- id: money
  size: 3
  type: bcd
- id: pokedex_mask
  size: 4
  type: u4
- id: unused
  size: 48
  type: u1[]
- id: checksum
  size: 1
  type: u1
  validate: {
    expr: "checksum == ((~sum(seq[:checksum].as_bytes())) & 0xFF)"
  }
