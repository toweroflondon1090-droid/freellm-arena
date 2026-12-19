meta:
  id: n64_sm64_eeprom_slot
  endian: be
seq:
  - id: reserved0
    size: 11
  - id: flags
    type: u1
  - id: bob_omb_stars
    type: u1
  - id: whomp_stars
    type: u1
  - id: jolly_roger_stars
    type: u1
  - id: reserved1
    size: 22
  - id: bob_omb_coins
    type: u1
  - id: reserved2
    size: 14
  - id: magic
    size: 2
    contents: "DA"
  - id: checksum
    type: u2