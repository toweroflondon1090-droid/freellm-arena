meta:
  id: gba_kirby_katam_slot
  title: Kirby & The Amazing Mirror (GBA SRAM 64-byte Slot)
  platform: GBA
  mode: from_scratch
  default_filename: katm_slot.bin
  has_checksum: true
  description: 64-byte little-endian save slot for Kirby & The Amazing Mirror.
fields:
  - name: completion_pct
    label: Completion Percentage
    type: int
    default: 0
  - name: mirror_shards
    label: Mirror Shards
    type: int
    default: 0
  - name: spray_paints
    label: Spray Paints
    type: int
    default: 0
  - name: hp
    label: Health Points
    type: int
    default: 1
  - name: lives
    label: Lives
    type: int
    default: 0
presets:
  - name: Default
    values:
      completion_pct: 0
      mirror_shards: 0
      spray_paints: 0
      hp: 1
      lives: 0
  - name: Maxed
    values:
      completion_pct: 100
      mirror_shards: 255
      spray_paints: 65535
      hp: 12
      lives: 99