meta:
  id: snes_alttp_slot
  title: "Zelda: A Link to the Past (SNES SRAM 64-byte Slot)"
  platform: SNES
  mode: from_scratch
  default_filename: alttp_slot.bin
  has_checksum: true
  description: "64-byte little-endian save slot for Zelda: A Link to the Past on SNES."
seq:
  - id: rupees
    type: u2
    size: 2
    label: Rupees
  - id: max_hp
    type: u1
    size: 1
    label: Max HP
  - id: cur_hp
    type: u1
    size: 1
    label: Current HP
  - id: sword
    type: u1
    size: 1
    label: Sword
  - id: shield
    type: u1
    size: 1
    label: Shield
  - id: armor
    type: u1
    size: 1
    label: Armor
  - id: pendants_mask
    type: u1
    size: 1
    label: Pendants Mask
  - id: crystals_mask
    type: u1
    size: 1
    label: Crystals Mask
  - id: padding
    type: u1
    size: 53
    label: Padding
  - id: checksum
    type: u2
    size: 2
    label: Checksum