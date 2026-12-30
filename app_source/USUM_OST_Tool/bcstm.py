"""BCSTM decoder adapted from vgmstream r2168 reference sources:

- src/meta/bcstm.c           (header/section/INFO parsing, offsets, codec switch)
- src/coding/ngc_dsp_decoder.c (NGC DSP decode: raw s16 coefs, <<11/>>11 math)

Reference: https://github.com/vgmstream/vgmstream (tag r2168)
Upstream tag commit: d9875b1fff307e4759dfb85e49e3d5e6fb196f7c
The exact upstream COPYING notice is included at
licenses/runtime/vgmstream-COPYING.txt.
See THIRD_PARTY.md and third_party_sources/VGMSTREAM_PORT_PROVENANCE.md.
"""
import struct
from array import array


def _u16le(d, o):
    return struct.unpack_from("<H", d, o)[0]

def _u32le(d, o):
    return struct.unpack_from("<I", d, o)[0]

def _s32le(d, o):
    return struct.unpack_from("<i", d, o)[0]

def _s16le(d, o):
    return struct.unpack_from("<h", d, o)[0]


class BCSTMError(ValueError):
    pass


def last_block_size(data, info_offset):
    """INFO+0x44 — interleave_last_block_size (vgmstream bcstm.c). The final
    interleaved block per channel can be shorter than interleave_block_size;
    ignoring it truncates the tail (right where loop_end == num_samples lives)."""
    if info_offset and len(data) >= info_offset + 0x48:
        return _u32le(data, info_offset + 0x44)
    return 0


def frame_geometry(codec, interleave, channels):
    """(frame_bytes, samples_per_frame, block_size) — DSP frame = 8 bytes /
    14 samples, PCM16 = 2/1, PCM8 = 1/1; stereo uses layout_interleave blocks."""
    if codec == 0x02:
        fb, spf = 8, 14
    elif codec == 0x01:
        fb, spf = 2, 1
    elif codec == 0x00:
        fb, spf = 1, 1
    else:
        return 0, 0, 0
    block = interleave if channels > 1 else fb
    if channels > 1 and (block % fb or block == 0):
        block = fb * channels
    return fb, spf, block


def layout_bounds(codec, interleave, channels, avail, last_block):
    """(frame_bytes, samples_per_frame, block, full_blocks, tail_bytes).

    vgmstream layout_interleave semantics (src/ decoding): stereo / multi-channel
    data alternates blocks of interleave_block_size bytes per channel and the
    FINAL block per channel is interleave_last_block_size bytes (INFO + 0x44).
    When no last-block size is stored, leftover bytes are split per channel
    (legacy behaviour). tail_bytes is the number of bytes readable for each
    channel after the complete alternating blocks.
    """
    fb, spf, block = frame_geometry(codec, interleave, channels)
    if not fb or avail <= 0:
        return fb, spf, block, 0, 0
    if channels == 1:
        return fb, spf, block, 0, 0
    full_blocks = avail // (block * channels)
    rest = avail - full_blocks * block * channels
    if not rest:
        return fb, spf, block, full_blocks, 0
    tail = min(last_block, block) if last_block else 0
    if tail * channels > rest:
        tail = rest // channels        # truncated final block (short file)
    return fb, spf, block, full_blocks, tail


def channel_frames(codec, interleave, channels, avail, last_block):
    """Decodeable sample count from the actual DATA layout (full interleaved
    blocks + the shorter last block per channel)."""
    fb, spf, block, full_blocks, tail = layout_bounds(
        codec, interleave, channels, avail, last_block)
    if not fb:
        return 0
    if channels == 1:
        return avail // fb * spf
    return (full_blocks * (block // fb) + tail // fb) * spf


def parse_bcstm(data):
    """Parse a BCSTM file. Returns dict with codec, channels, sample_rate,
    num_samples, loop_start, interleave, interleave_last_block_size,
    seek_offset, start_offset, coefs."""
    if len(data) < 0x20 or data[0:4] != b"CSTM":
        raise BCSTMError("missing/incorrect 'CSTM' magic")
    if _u16le(data, 0x04) != 0xFEFF:
        raise BCSTMError("missing UTF-16 BOM (0xFEFF) at 0x04")

    info_offset = seek_offset = data_offset = 0
    section_count = _u16le(data, 0x10)
    for i in range(section_count):
        base = 0x14 + i * 0x0C
        if base + 0x0C > len(data):
            break
        section_id = _u16le(data, base)
        off = _u32le(data, base + 0x04)
        if section_id == 0x4000:
            info_offset = off
        elif section_id == 0x4001:
            seek_offset = off
        elif section_id == 0x4002:
            data_offset = off

    if info_offset == 0 or data[info_offset:info_offset + 4] != b"INFO":
        raise BCSTMError("missing/incorrect 'INFO' section")
    if data_offset == 0:
        raise BCSTMError("missing DATA section")

    codec = data[info_offset + 0x20]
    loop_flag = data[info_offset + 0x21]
    loop_end = _s32le(data, info_offset + 0x30)   # vgmstream INFO + 0x30
    channels = data[info_offset + 0x22]
    if channels < 1 or channels > 2:
        raise BCSTMError(f"unsupported channel count {channels}")

    sample_rate = _s32le(data, info_offset + 0x24)
    loop_start = _s32le(data, info_offset + 0x28)
    num_samples = _s32le(data, info_offset + 0x2c)
    interleave = _u32le(data, info_offset + 0x34)
    start_offset = data_offset + 0x20  # vgmstream: data_offset + 0x20
    last_block = last_block_size(data, info_offset)

    if codec == 0x02:  # NGC DSP: per-channel coefficient table via channel info chain
        coefs = []
        channel_indexes = info_offset + 0x08 + _u32le(data, info_offset + 0x1C)
        for ch in range(channels):
            channel_info_offset = channel_indexes + _u32le(
                data, channel_indexes + 0x04 + (ch * 0x08) + 0x04)
            coefs_offset = channel_info_offset + _u32le(data, channel_info_offset + 0x04)
            coefs.append([_s16le(data, coefs_offset + c * 0x02) for c in range(16)])
    else:
        coefs = [[0] * 16] * channels

    return {
        "codec": codec,
        "channels": channels,
        "sample_rate": sample_rate,
        "num_samples": num_samples,
        "loop_start": loop_start,
        "loop_flag": loop_flag,
        "interleave": interleave,
        "interleave_last_block_size": last_block,
        "info_offset": info_offset,
        "start_offset": start_offset,
        "coefs": coefs,
        "data": data,
    }

def decode_to_samples(info, should_stop=None):
    """Decode audio data into a flat interleaved int16 sample list.

    Stereo layouts follow vgmstream layout_interleave: channel data is laid
    out in blocks of interleave bytes, alternating channel 0 / channel 1.
    """
    codec = info["codec"]
    channels = info["channels"]
    data = info["data"]
    start = info["start_offset"]
    avail = len(data) - start

    if codec not in (0x00, 0x01, 0x02):
        raise BCSTMError("unsupported codec 0x%02X (IMA/ADPCM not supported)" % codec)

    # Geometry + byte accounting come from layout_bounds()/channel_frames() so
    # the decoder and the diagnostics (hdr_stats/seam_diag) never disagree:
    # full alternating interleave blocks, then the shorter tail block per
    # channel described by interleave_last_block_size (INFO + 0x44).
    last_block = info.get("interleave_last_block_size") or 0
    frame_bytes, samples_per_frame, block, full_blocks, tail_bytes = \
        layout_bounds(codec, info["interleave"], channels, avail, last_block)
    if not frame_bytes:
        raise BCSTMError("unsupported codec 0x%02X (IMA/ADPCM not supported)" % codec)
    frames_per_block = block // frame_bytes
    cap = channel_frames(codec, info["interleave"], channels, avail, last_block)

    n = min(info["num_samples"], cap)
    if n <= 0:
        raise BCSTMError("no audio data")

    out = array('h', [0]) * (n * channels)
    coefs = info["coefs"]
    tail_start = start + full_blocks * block * channels
    for ch in range(channels):
        pos = 0
        decoded = 0
        hist1 = hist2 = 0
        coef = coefs[ch] if codec == 0x02 else None
        while decoded < n:
            if should_stop is not None and should_stop.is_set():
                raise InterruptedError("stopped by user")
            if channels == 1:
                off = start + pos
            else:
                f = pos // frame_bytes
                blk = f // frames_per_block
                rem = (f - blk * frames_per_block) * frame_bytes
                if blk < full_blocks:
                    off = start + blk * block * channels + ch * block + rem
                else:
                    off = tail_start + ch * tail_bytes + rem
            if off + frame_bytes > len(data):
                break
            if codec == 0x02:
                header = data[off]
                scale = 1 << (header & 0x0F)
                ci = (header >> 4) & 0x0F
                if ci > 7:   # vgmstream clamps index > 7
                    ci = 7
                c1 = coef[ci * 2 + 0]
                c2 = coef[ci * 2 + 1]
                for b in range(1, frame_bytes):
                    nibbles = data[off + b]
                    for half in range(2):
                        nib = nibbles >> 4 if half == 0 else nibbles & 0x0F
                        if nib > 7:
                            nib -= 16   # get_high/low_nibble_signed
                        s = (nib * scale) << 11
                        s = (s + 1024 + c1 * hist1 + c2 * hist2) >> 11
                        if s > 32767:
                            s = 32767
                        elif s < -32768:
                            s = -32768
                        if decoded >= n:
                            break
                        out[decoded * channels + ch] = s
                        hist2 = hist1
                        hist1 = s
                        decoded += 1
            elif codec == 0x01:
                out[decoded * channels + ch] = _s16le(data, off)
                decoded += 1
            else:
                out[decoded * channels + ch] = (data[off] - 128) << 8
                decoded += 1
            pos += frame_bytes
    return out

def samples_to_wav(samples, sample_rate, channels, should_stop=None):
    """Build a RIFF/WAV byte string from int16 samples."""
    data = bytearray()
    for offset in range(0, len(samples), 65536):
        if should_stop is not None and should_stop.is_set():
            raise InterruptedError("stopped by user")
        block = samples[offset:offset + 65536]
        data.extend(struct.pack("<%dh" % len(block), *block))
    return (
        b"RIFF" + struct.pack("<I", 36 + len(data)) + b"WAVEfmt "
        + struct.pack(
            "<IHHIIHH", 16, 1, channels, sample_rate,
            sample_rate * channels * 2, channels * 2, 16
        )
        + b"data" + struct.pack("<I", len(data)) + data
    )


def convert_bcstm_to_wav_bytes(path, should_stop=None):
    with open(path, "rb") as f:
        info = parse_bcstm(f.read())
    samples = decode_to_samples(info, should_stop)
    return samples_to_wav(samples, info["sample_rate"], info["channels"])
