meta:
  id: snes_super_metroid_slot
  title: Super Metroid (SNES SRAM 64-byte Slot)
  platform: SNES
  mode: hybrid
  default_filename: super_metroid_slot.bin
  has_checksum: true
  description: 64-byte little-endian binary slot for Super Metroid on SNES.
seq:
  - id: energy
    type: u2
    size: 2
  - id: max_energy
    type: u2
    size: 2
  - id: missiles
    type: u2
    size: 2
  - id: super_missiles
    type: u2
    size: 2
  - id: power_bombs
    type: u2
    size: 2
  - id: items_mask
    type: u2
    size: 2
  - id: padding
    type: u1
    size: 48
  - id: checksum
    type: u2
    size: 2
  - id: complement
    type: u2
    size: 2