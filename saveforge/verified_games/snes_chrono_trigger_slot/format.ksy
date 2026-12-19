meta:
  id: snes_chrono_trigger_slot
  title: "Chrono Trigger (SNES SRAM 64-byte Slot)"
  file-extension: bin
  endian-le: true

seq:
  - id: lead_char
    type: u1
  - id: party2
    type: u1
  - id: party3
    type: u1
  - id: gold
    size: 3
  - id: chapter
    type: u1
  - id: reserved
    size: 55
  - id: checksum
    type: u2
    size: 2