"""Language-file parsing + track numbering + metadata helpers (Japanese-safe).

Actual format (user's language/jp.txt etc., UTF-8 with BOM):
  001  example.dspadpcm.wav -> Example title.wav
Numbered rules; keys match BCSTM stems (extension-insensitive). A quoted
legacy variant ('old' -> 'new') is also accepted.
"""
import os
import re
import sys

RULE_RE = re.compile(
    r"^\s*(\d{1,3})\s+([^->→]+?)\s*(?:->|→|⇒|=>)\s*(.+?)\s*$")
QUOTED_RE = re.compile(
    r"'([^']+)'\s*(?:->|→|⇒|=>)\s*'([^']+)'", re.IGNORECASE)


class RenameRules(dict):
    """Parsed filename mappings with identifiers supplied by Japanese fallback."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fallback_keys = set()


def _stem(name):
    base = os.path.basename(name).replace("\\", "/")
    return os.path.splitext(base)[0].lower()


def load_rename_rules(text):
    """Parse rules in file order -> dict stem -> (track_no, new_stem)."""
    rules = RenameRules()
    for line in text.splitlines():
        m = RULE_RE.match(line)
        if m:
            track_no = int(m.group(1))
            key = _stem(m.group(2))
            new_stem = os.path.splitext(m.group(3).strip())[0]
            if key and new_stem:
                rules[key] = (track_no, new_stem)
            continue
        m = QUOTED_RE.search(line)
        if m:
            key = _stem(m.group(1))
            new_stem = os.path.splitext(m.group(2).strip())[0]
            digits = re.match(r"^\s*(\d+)", new_stem)
            track_no = int(digits.group(1)) if digits else None
            if key and new_stem:
                rules[key] = (track_no, new_stem)
    return rules


def lookup(rules, filename):
    """Match a BCSTM file name to a rule; returns (track_no, new_stem) or None."""
    return rules.get(_stem(filename))


def artist_from_filename(filename):
    """Auto-detect artist from file name (case-insensitive); default None."""
    low = filename.lower()
    if "pokemonsoundteam" in low or "pokemon_sound_team" in low:
        return "Pokémon Sound Team"
    if "gamesound" in low:
        return "GameSound"
    return None


# ---------------------------------------------------------------------------
# Title-language files (language/*.txt) -- dev and packaged (_internal) layouts
# ---------------------------------------------------------------------------
DEFAULT_LANGUAGE = "ja"

LANGUAGE_LABELS = {
    "ja": "日本語", "jp": "日本語", "en": "English",
    "ko": "한국어", "zh-CN": "简体中文", "zh-TW": "繁體中文",
}

LANGUAGE_FILES = {"ja": "jp", "jp": "jp", "en": "en", "ko": "ko",
                  "zh-CN": "zh-CN", "zh-TW": "zh-TW"}


def bundle_dir():
    """PyInstaller bundle dir (_MEIPASS), or None when running from source."""
    return getattr(sys, "_MEIPASS", None)


def app_dir():
    """Directory of the exe (packaged) or of this module (dev)."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def data_root():
    """Folder holding sound_UM/sound_US/artwork (next to exe when packaged)."""
    if getattr(sys, "frozen", False):
        return app_dir()
    return os.path.normpath(os.path.join(app_dir(), os.pardir))


_external_language_dir = None


def set_language_directory(path):
    """Use a user-supplied title map directory without bundling its contents."""
    global _external_language_dir
    _external_language_dir = os.path.abspath(os.path.expanduser(path)) if path else None


def language_roots():
    """Existing language folders, most authoritative first."""
    candidates = []
    if _external_language_dir:
        candidates.append(_external_language_dir)
    bundle = bundle_dir()
    if bundle:
        candidates.append(os.path.join(bundle, "language"))
    candidates.append(os.path.join(app_dir(), "_internal", "language"))
    candidates.append(os.path.join(app_dir(), "language"))
    candidates.append(os.path.join(data_root(), "language"))
    roots = []
    for c in candidates:
        if os.path.isdir(c) and c not in roots:
            roots.append(c)
    return roots


def available_languages():
    """Canonical supported language IDs and localized labels."""
    return [(key, LANGUAGE_LABELS[key]) for key in
            ("ja", "en", "ko", "zh-CN", "zh-TW")]


def language_label(key):
    """Human-readable label for a language key."""
    return LANGUAGE_LABELS.get(key, key)


def find_language_file(key=None):
    """Path of the language file for key (jp default); None if nothing found.
    The legacy rename.txt next to the app folder counts as a fallback."""
    key = (key or DEFAULT_LANGUAGE).strip()
    file_key = LANGUAGE_FILES.get(key, LANGUAGE_FILES.get(key.lower(), key))
    for root in language_roots():
        for cand in (os.path.join(root, file_key + ".txt"),
                     os.path.join(root, file_key + ".TXT")):
            if os.path.isfile(cand):
                return cand
    legacy = os.path.join(data_root(), "rename.txt")
    if os.path.isfile(legacy):
        return legacy
    bundle = bundle_dir()
    if bundle and os.path.isfile(os.path.join(bundle, "rename.txt")):
        return os.path.join(bundle, "rename.txt")
    return None


def load_language_rules(key=None):
    """Rename rules with fallbacks: requested language -> jp -> any other
    language file -> legacy rename.txt. Returns (rules, path, used_key)."""
    wanted = (key or DEFAULT_LANGUAGE).strip()
    path = find_language_file(wanted)
    if path:
        with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
            rules = load_rename_rules(f.read())
    else:
        rules = RenameRules()
    fallback_keys = set()
    if wanted != "ja":
        jp_path = find_language_file("ja")
        if jp_path:
            with open(jp_path, "r", encoding="utf-8-sig", errors="replace") as f:
                japanese = load_rename_rules(f.read())
            for identifier, rule in japanese.items():
                if identifier not in rules:
                    rules[identifier] = rule
                    fallback_keys.add(identifier)
            path = path or jp_path
    rules.fallback_keys = fallback_keys
    if rules:
        used = "ja" if wanted == "jp" else wanted
        return rules, path, used
    return rules, None, wanted
