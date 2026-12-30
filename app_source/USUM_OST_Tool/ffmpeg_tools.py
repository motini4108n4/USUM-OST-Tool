"""FFmpeg conversion + metadata tagging helpers.

ffmpeg is bundled next to the project (USUM_OST_Tool_Files\\ffmpeg\\bin).
- WAV  : ffmpeg pcm_s16le/s24le/s32le (direct copy when settings are default),
         tagged with ID3v2 inside the RIFF "id3" chunk (mutagen WAVE)
- FLAC : ffmpeg -codec flac
- ALAC : ffmpeg -codec alac -> .m4a (tagged via mutagen MP4)
- MP3  : ffmpeg -codec libmp3lame -b:a 320k, tagged via ffmpeg -metadata rewrap
         (id3v2.3), with mutagen fallback.
Cover art embedded via mutagen (FLACpicture / MP4 covr / ID3 APIC).
"""
import os
import sys
import subprocess

_NO_WINDOW = (subprocess.CREATE_NO_WINDOW
              if getattr(sys, "frozen", False) or os.name == "nt" else 0)


class FFmpegError(RuntimeError):
    """ffmpeg invocation failed."""


def _exe_dir():
    """Directory of the app source (dev) or the packaged exe (frozen)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def _bundle_dir():
    """PyInstaller bundle root (onedir ``_internal`` or onefile temp dir)."""
    return getattr(sys, "_MEIPASS", None)


FFMPEG_CANDIDATES = [
    # Packaged distribution: ffmpeg bundled as PyInstaller data.
    (os.path.join(_bundle_dir(), "ffmpeg", "bin", "ffmpeg.exe")
     if _bundle_dir() else ""),
    # Packaged distribution: ffmpeg bundled inside the dist root.
    os.path.join(_exe_dir(), "ffmpeg", "bin", "ffmpeg.exe"),
    # Development layout: USUM_OST_Tool_Files\ffmpeg\bin (parent of app dir).
    os.path.join(_exe_dir(), os.pardir, "ffmpeg", "bin", "ffmpeg.exe"),
    os.path.join(os.environ.get("STRATA_DATA_PATH", ""), "ffmpeg", "bin", "ffmpeg.exe"),
    "ffmpeg",
]

FORMATS = {
    "WAV": (".wav", None),
    "FLAC": (".flac", ["-codec", "flac"]),
    "Apple Lossless (ALAC)": (".m4a", ["-codec", "alac"]),
    "MP3": (".mp3", ["-codec", "libmp3lame", "-b:a", "320k"]),
}

# --- 高度な設定 (advanced format settings) ----------------------------------
# Choices are (label, value) pairs so the GUI can show Japanese labels while
# passing plain values to ffmpeg. None value means "keep the source".
SAMPLE_RATE_CHOICES = [
    ("元のレート (source)", None),
    ("44100 Hz", 44100),
    ("48000 Hz", 48000),
]
CHANNEL_CHOICES = [
    ("元のチャンネル (source)", None),
    ("モノ (mono)", 1),
    ("ステレオ (stereo)", 2),
]
# ffmpeg encoders: flac -> s16/s24/s32, alac -> s16p/s32p (s32p encodes as
# 24-bit, ALAC's max), libmp3lame -> resamples to MPEG rates, WAV -> pcm 16/24/32.
BIT_DEPTH_CHOICES = {
    "WAV": [("16-bit", 16), ("24-bit", 24), ("32-bit", 32)],
    "FLAC": [("16-bit", 16), ("32-bit", 32)],
    "Apple Lossless (ALAC)": [("16-bit", 16), ("32-bit", 32)],
    "MP3": [],
}
PCM_CODECS = {16: "pcm_s16le", 24: "pcm_s24le", 32: "pcm_s32le"}
FLAC_COMPRESSION_CHOICES = [
    ("0 (最速 / fastest)", 0),
    ("1", 1),
    ("2", 2),
    ("3", 3),
    ("4", 4),
    ("5 (既定 / default)", 5),
    ("6", 6),
    ("7", 7),
    ("8 (最高圧縮 / best)", 8),
]
MP3_BITRATE_CHOICES = [
    ("128 kbps", 128),
    ("192 kbps", 192),
    ("256 kbps", 256),
    ("320 kbps", 320),
]
MP3_MODE_CHOICES = [
    ("CBR (固定ビットレート)", "cbr"),
    ("VBR 高品質 (q2)", "vbr2"),
    ("VBR 標準 (q4)", "vbr4"),
]
DEFAULT_SETTINGS = {
    "sample_rate": None,
    "channels": None,
    "bit_depth": 16,
    "flac_level": 5,
    "mp3_bitrate": 320,
    "mp3_mode": "cbr",
}


def build_encode_args(fmt, settings=None):
    """Encoder args for `fmt` honouring the advanced settings.

    Returns None when nothing has to change: WAV output is then written
    straight from the decoded 16-bit PCM (no ffmpeg needed).
    """
    s = dict(DEFAULT_SETTINGS)
    if settings:
        for key in DEFAULT_SETTINGS:
            if key in settings:
                s[key] = settings[key]
    _ext, base = FORMATS[fmt]
    args = []
    if s["sample_rate"]:
        args += ["-ar", str(int(s["sample_rate"]))]
    if s["channels"]:
        args += ["-ac", str(int(s["channels"]))]
    if fmt == "WAV":
        if not args and s["bit_depth"] == 16:
            return None
        return args + ["-codec", PCM_CODECS.get(s["bit_depth"], "pcm_s16le")]
    if fmt == "FLAC":
        # flac encoder accepts s16/s24/s32; the UI offers 16 and 32 only.
        sample_fmt = "s16" if s["bit_depth"] <= 16 else "s32"
        return args + ["-codec", "flac", "-sample_fmt", sample_fmt,
                       "-compression_level", str(int(s["flac_level"]))]
    if fmt == "Apple Lossless (ALAC)":
        # ffmpeg's ALAC encoder accepts only planar formats: s16p (16-bit)
        # and s32p (encoded as 24 bits, ALAC's maximum bit depth).
        sample_fmt = "s16p" if s["bit_depth"] <= 16 else "s32p"
        return args + ["-codec", "alac", "-sample_fmt", sample_fmt]
    if fmt.startswith("MP3"):
        # libmp3lame only supports MPEG sample rates (8/11.025/16/22.05/24/
        # 32/44.1/48 kHz); ffmpeg resamples anything else automatically.
        if s["mp3_mode"] == "cbr":
            return args + ["-codec", "libmp3lame",
                           "-b:a", "%dk" % int(s["mp3_bitrate"])]
        return args + ["-codec", "libmp3lame",
                       "-q:a", str(int(s["mp3_mode"][3:]))]
    return list(base)


def describe_settings(fmt, settings=None):
    """Human-readable one-liner for the job log."""
    s = dict(DEFAULT_SETTINGS)
    if settings:
        for key in DEFAULT_SETTINGS:
            if key in settings:
                s[key] = settings[key]
    parts = []
    if fmt.startswith("MP3"):
        if s["mp3_mode"] == "cbr":
            parts.append("%dkbps CBR" % int(s["mp3_bitrate"]))
        else:
            parts.append("VBR q%s" % s["mp3_mode"][3:])
    else:
        if fmt != "Apple Lossless (ALAC)":
            parts.append("%d-bit" % int(s["bit_depth"]))
        if fmt == "FLAC":
            parts.append("compression %d" % int(s["flac_level"]))
    if s["sample_rate"]:
        parts.append("%d Hz" % int(s["sample_rate"]))
    if s["channels"]:
        parts.append("mono" if int(s["channels"]) == 1 else "stereo")
    return ", ".join(parts) if parts else "既定 (source)"


def find_ffmpeg():
    for cand in FFMPEG_CANDIDATES:
        if cand and os.path.isfile(cand):
            return cand
        if cand == "ffmpeg":
            from shutil import which
            found = which("ffmpeg")
            if found:
                return found
    return None


def run_ffmpeg(ffmpeg, args, should_stop=None):
    # Windowed (no-console) exe: without CREATE_NO_WINDOW every ffmpeg/ffprobe
    # call would pop up a console window for each converted file.
    proc = subprocess.Popen([ffmpeg] + args, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True,
                            creationflags=_NO_WINDOW)
    while True:
        if should_stop is not None and should_stop.is_set():
            if os.name == "nt":
                subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                               stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL,
                               creationflags=_NO_WINDOW, check=False)
            elif proc.poll() is None:
                proc.terminate()
            try:
                proc.communicate(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.communicate()
            raise InterruptedError("stopped by user")
        try:
            _stdout, stderr = proc.communicate(timeout=0.2)
            break
        except subprocess.TimeoutExpired:
            continue
    if proc.returncode != 0:
        tail = (stderr or "").strip().splitlines()
        msg = tail[-1] if tail else f"ffmpeg exit {proc.returncode}"
        raise FFmpegError(f"ffmpeg failed: {msg}")


def convert_wav(ffmpeg, wav_path, out_path, ffmpeg_args, should_stop=None):
    run_ffmpeg(ffmpeg, ["-y", "-i", wav_path] + ffmpeg_args + [out_path],
               should_stop)


ID3_FRAME_MAP = [("title", "TIT2"), ("artist", "TPE1"), ("album", "TALB"),
                 ("albumartist", "TPE2"), ("track", "TRCK"), ("disc", "TPOS"),
                 ("composer", "TCOM"), ("genre", "TCON"), ("year", "TDRC")]


def _apply_id3(tag_obj, tags, cover_bytes, cover_mime):
    """Write text frames + cover art into an ID3 tag object.

    Used both for MP3 (fresh ID3v2 tag) and for ID3-wrapped containers such as
    WAV/AIFF, where mutagen returns an ID3FileType whose tags are ID3 frames —
    assigning plain lists to those would raise TypeError.
    """
    from mutagen.id3 import (APIC, COMM, TALB, TCOM, TCON, TDRC, TIT2, TPE1,
                             TPE2, TPOS, TRCK)
    classes = {"TIT2": TIT2, "TPE1": TPE1, "TALB": TALB, "TPE2": TPE2,
               "TRCK": TRCK, "TPOS": TPOS, "TCOM": TCOM, "TCON": TCON,
               "TDRC": TDRC}
    # NOTE: mutagen 1.48 exposes FrameID as a class-level property object;
    # always use literal frame-ID strings as keys (ID3.add() keys frames
    # via FrameID, which silently drops them when saving).
    for key, frame_id in ID3_FRAME_MAP:
        if key in tags and not tags[key]:
            tag_obj.delall(frame_id)
        elif tags.get(key):
            tag_obj[frame_id] = classes[frame_id](encoding=3, text=[tags[key]])
    if tags.get("comment"):
        tag_obj["COMM"] = COMM(encoding=3, lang="eng", desc="",
                               text=[tags["comment"]])
    if cover_bytes:
        tag_obj["APIC"] = APIC(3, cover_mime, 3, "", cover_bytes)


def tag_file(path, tags, cover_bytes=None, cover_mime="image/png"):
    """Apply metadata tags + cover to flac/m4a/mp3 using mutagen.
    tags keys: title, artist, album, albumartist, track, disc, composer,
    genre, year, comment."""
    from mutagen import File
    from mutagen.flac import Picture
    from mutagen.mp3 import MP3
    from mutagen.mp4 import MP4, MP4Cover

    f = File(path)
    if f is None:
        raise FFmpegError("mutagen cannot open tagged file")

    if isinstance(f, MP3):                         # MP3: fresh ID3v2 tag
        from mutagen.id3 import ID3
        id3 = ID3()
        _apply_id3(id3, tags, cover_bytes, cover_mime)
        id3.save(path)
        return

    if isinstance(f, MP4):                          # M4A / MP4 container
        for key, atom in [("title", "\xa9nam"), ("artist", "\xa9ART"),
                          ("album", "\xa9alb"), ("albumartist", "aART"),
                          ("composer", "\xa9wrt"), ("genre", "\xa9gen"),
                          ("year", "\xa9day"), ("comment", "\xa9cmt")]:
            if key in tags and not tags[key]:
                f.pop(atom, None)
            elif tags.get(key):
                f[atom] = [tags[key]]
        if tags.get("track"):
            num, _sep, total = tags["track"].partition("/")
            f["trkn"] = [(int(num), int(total) if total else 0)]
        if tags.get("disc"):
            num, _sep, total = tags["disc"].partition("/")
            f["disk"] = [(int(num), int(total) if total else 0)]
        if cover_bytes:
            imageformat = (MP4Cover.FORMAT_PNG if cover_mime == "image/png"
                           else MP4Cover.FORMAT_JPEG)
            f["covr"] = [MP4Cover(cover_bytes, imageformat=imageformat)]
        f.save()
        return

    from mutagen.id3 import ID3FileType
    if isinstance(f, ID3FileType):        # AIFF etc.: ID3v2 in own container
        if f.tags is None:
            f.add_tags()                  # container-specific ID3 subclass
        _apply_id3(f.tags, tags, cover_bytes, cover_mime)
        f.save()
        return

    try:
        from mutagen.wave import WAVE     # mutagen >= 1.33
    except ImportError:
        WAVE = None
    if WAVE is not None and isinstance(f, WAVE):   # WAV: ID3v2 in RIFF 'id3'
        if f.tags is None:
            f.add_tags()                  # _WaveID3 -> writes the RIFF chunk
        _apply_id3(f.tags, tags, cover_bytes, cover_mime)
        f.save()
        return

    if hasattr(f, "add_picture") and cover_bytes:   # FLAC
        pic = Picture()
        pic.data = cover_bytes
        pic.mime = cover_mime
        pic.type = 3
        f.add_picture(pic)
    # Preserve the existing YEAR field; Vorbis DATE is the standard release date.
    if tags.get("year"):
        tags = dict(tags)
        tags["date"] = tags["year"]
    for key, value in tags.items():
        if key in ("artist", "album", "albumartist", "composer") and not value:
            f.pop(key, None)
        elif value:
            f[key] = [value]
    f.save()
