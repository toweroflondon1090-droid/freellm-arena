meta:
  id: pc_zlib_crc32_indie
  title: Indie PC Compressed Save (Zlib + CRC32 Container)
  file-extension: dat
  endian: le
  encoding: ascii

seq:
  - id: magic
    type: str
    size: 4
    contents: 'SVFG'
  - id: version
    type: u2
  - id: uncompressed_len
    type: u4
  - id: stored_crc32
    type: u4
  - id: compressed_data
    type: bytes
    process: zlib.inflate

type: bytes
process: zlib.deflate

instances:
  json_payload:
    pos: 14
    type: str
    encoding: utf-8
    size: _io.read_u4()
    process: zlib.inflate

enums:
  version_enum:
    1: version_1