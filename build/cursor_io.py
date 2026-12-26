"""Spec-compliant Windows .cur and .ani binary encoder (uncompressed 32-bit BGRA DIB)."""

import struct
from typing import Dict, List, Optional, Tuple
import numpy as np
from PIL import Image


def _encode_dib_bgra(img: Image.Image) -> bytes:
    """Encode an RGBA PIL Image as a bottom-up 32-bit uncompressed BGRA DIB + 1bpp AND mask."""
    rgba = np.array(img.convert("RGBA"), dtype=np.uint8)
    h, w, _ = rgba.shape

    # BITMAPINFOHEADER (40 bytes); biHeight is 2*h for XOR + AND masks combined
    header = struct.pack(
        "<IIIHHIIIIII",
        40,          # biSize
        w,           # biWidth
        h * 2,       # biHeight
        1,           # biPlanes
        32,          # biBitCount
        0,           # biCompression = BI_RGB
        w * h * 4,   # biSizeImage
        0,           # biXPelsPerMeter
        0,           # biYPelsPerMeter
        0,           # biClrUsed
        0,           # biClrImportant
    )

    # Bottom-up BGRA pixel array (XOR mask)
    xor_arr = rgba[::-1, :, [2, 1, 0, 3]].copy()
    # Zero RGB where alpha == 0 for cleaner blending on legacy renderers
    zero_mask = xor_arr[:, :, 3] == 0
    xor_arr[zero_mask, :3] = 0
    xor_bytes = xor_arr.tobytes()

    # Bottom-up 1bpp AND mask, each row padded to 4-byte boundary
    # Bit = 1 means transparent (keep screen pixel), Bit = 0 means opaque (use XOR pixel)
    alpha_bu = rgba[::-1, :, 3]
    row_bytes = ((w + 31) // 32) * 4
    and_buf = bytearray(row_bytes * h)
    for y in range(h):
        row = alpha_bu[y]
        row_off = y * row_bytes
        for x in range(w):
            if row[x] < 128:
                and_buf[row_off + (x >> 3)] |= 0x80 >> (x & 7)

    return header + xor_bytes + bytes(and_buf)


def encode_cur_bytes(
    frames_by_size: Dict[int, Image.Image],
    hotspots_by_size: Dict[int, Tuple[int, int]],
) -> bytes:
    """Build an in-memory Windows .cur file from size->RGBA Image and size->(hx, hy) maps."""
    sizes = sorted(frames_by_size.keys())
    count = len(sizes)
    header = struct.pack("<HHH", 0, 2, count)  # reserved=0, type=2 (CUR), count

    entries = []
    payloads = []
    offset = 6 + 16 * count

    for sz in sizes:
        img = frames_by_size[sz]
        if img.size != (sz, sz):
            img = img.resize((sz, sz), Image.Resampling.LANCZOS)
        dib = _encode_dib_bgra(img)
        hx, hy = hotspots_by_size[sz]
        hx = max(0, min(sz - 1, int(hx)))
        hy = max(0, min(sz - 1, int(hy)))
        w_byte = 0 if sz >= 256 else sz
        h_byte = 0 if sz >= 256 else sz
        entry = struct.pack(
            "<BBBBHHII",
            w_byte,
            h_byte,
            0,        # bColorCount
            0,        # bReserved
            hx,       # wPlanes -> xHotspot for CUR
            hy,       # wBitCount -> yHotspot for CUR
            len(dib),
            offset,
        )
        entries.append(entry)
        payloads.append(dib)
        offset += len(dib)

    return header + b"".join(entries) + b"".join(payloads)


def write_cur(
    path: str,
    frames_by_size: Dict[int, Image.Image],
    hotspots_by_size: Dict[int, Tuple[int, int]],
) -> bytes:
    """Write a Windows .cur file and return its raw bytes."""
    data = encode_cur_bytes(frames_by_size, hotspots_by_size)
    with open(path, "wb") as f:
        f.write(data)
    return data


def _riff_chunk(fourcc: bytes, data: bytes) -> bytes:
    pad = b"\x00" if (len(data) & 1) else b""
    return fourcc + struct.pack("<I", len(data)) + data + pad


def _riff_list(list_type: bytes, chunks: List[bytes]) -> bytes:
    body = list_type + b"".join(chunks)
    return _riff_chunk(b"LIST", body)


def write_ani(
    path: str,
    cur_frames_bytes: List[bytes],
    jiffies: int = 4,
    rates: Optional[List[int]] = None,
    title: str = "Gemini-chan Cursor",
    author: str = "Gemini Neko Cursors",
) -> None:
    """Write a spec-compliant Windows RIFF ACON .ani animated cursor file."""
    n = len(cur_frames_bytes)
    assert n >= 1, "ANI requires at least one frame"
    if rates is not None:
        assert len(rates) == n, f"rates length ({len(rates)}) must match frames ({n})"

    # INFO metadata
    inam = _riff_chunk(b"INAM", title.encode("ascii", errors="replace") + b"\x00")
    iart = _riff_chunk(b"IART", author.encode("ascii", errors="replace") + b"\x00")
    info_list = _riff_list(b"INFO", [inam, iart])

    # anih chunk (36 bytes): cbSize, nFrames, nSteps, iWidth, iHeight, iBitCount, nPlanes, iDispRate, bfAttributes
    # bfAttributes = 1 => AF_ICON (frames are complete ICO/CUR payloads)
    anih_data = struct.pack(
        "<9I",
        36,       # cbSize
        n,        # nFrames
        n,        # nSteps
        0,        # iWidth (0 = read from icon)
        0,        # iHeight
        0,        # iBitCount
        1,        # nPlanes
        jiffies,  # iDispRate (1/60 sec units)
        1,        # bfAttributes (AF_ICON)
    )
    anih = _riff_chunk(b"anih", anih_data)

    # Optional per-frame 'rate' chunk (1/60 sec jiffies per frame)
    rate_chunk = _riff_chunk(b"rate", struct.pack(f"<{n}I", *rates)) if rates else b""

    # fram list containing individual 'icon' chunks
    icon_chunks = [_riff_chunk(b"icon", frame) for frame in cur_frames_bytes]
    fram_list = _riff_list(b"fram", icon_chunks)

    body = b"ACON" + info_list + anih + rate_chunk + fram_list
    riff = _riff_chunk(b"RIFF", body)

    with open(path, "wb") as f:
        f.write(riff)
