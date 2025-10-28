
# src/pantun.py
from __future__ import annotations

import base64
import json
import os
from typing import List

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

def _load_maps():
    with open(os.path.join(DATA_DIR, "base64_map.json"), "r", encoding="utf-8") as f:
        data = json.load(f)
    with open(os.path.join(DATA_DIR, "rima_a.txt"), "r", encoding="utf-8") as f:
        rima_a = [w.strip() for w in f if w.strip()]
    with open(os.path.join(DATA_DIR, "rima_b.txt"), "r", encoding="utf-8") as f:
        rima_b = [w.strip() for w in f if w.strip()]
    return data["forward"], data["reverse"], rima_a, rima_b

B64_FWD, B64_REV, RIMA_A, RIMA_B = _load_maps()

def to_base64(text: str) -> str:
    return base64.b64encode(text.encode("utf-8")).decode("ascii")

def from_base64(b64: str) -> str:
    return base64.b64decode(b64.encode("ascii")).decode("utf-8")

def _chunk(lst: list, n: int) -> list:
    return [lst[i:i+n] for i in range(0, len(lst), n)]

def _map_b64_to_words(b64: str) -> list:
    words = []
    for ch in b64:
        if ch not in B64_FWD:
            raise ValueError(f"Karakter Base64 tak terpetakan: {ch!r}")
        words.append(B64_FWD[ch])
    return words

def _map_words_to_b64(words: list) -> str:
    out = []
    for w in words:
        if w not in B64_REV:
            raise ValueError(f"Kata tidak dikenal dalam pantun: {w!r}")
        out.append(B64_REV[w])
    return "".join(out)

def _pick_rhyme_word(idx_line: int, idx_stanza: int) -> str:
    # ABAB per stanza: line 0 -> A, 1 -> B, 2 -> A, 3 -> B
    if idx_line in (0, 2):
        return RIMA_A[(idx_stanza + idx_line) % len(RIMA_A)]
    return RIMA_B[(idx_stanza + idx_line) % len(RIMA_B)]

def encode_to_pantun(payload: str) -> str:
    """
    Convert arbitrary text to pantun(s).
    Each stanza has 4 lines; each line has 3 payload words + 1 rhyme word.
    """
    b64 = to_base64(payload)
    words = _map_b64_to_words(b64)

    stanzas_payload = _chunk(words, 12)  # 3 words x 4 lines
    stanzas_out = []  # kumpulan bait
    for s_idx, stanza in enumerate(stanzas_payload):
        lines = _chunk(stanza, 3)
        while len(lines) < 4:
            lines.append([])
        stanza_lines = []
        for l_idx in range(4):
            line_words = list(lines[l_idx])
            while len(line_words) < 3:
                line_words.append(B64_FWD["="])
            rhyme = _pick_rhyme_word(l_idx, s_idx)
            full_line = line_words + [rhyme]
            stanza_lines.append(" ".join(full_line))
        # gabungkan 4 baris untuk 1 bait
        stanzas_out.append("\n".join(stanza_lines))

    # pisahkan antar bait dengan satu baris kosong
    return "\n\n".join(stanzas_out)

def decode_from_pantun(pantun_text: str) -> str:
    lines = [ln.strip() for ln in pantun_text.strip().splitlines() if ln.strip()]
    words = []
    for ln in lines:
        parts = ln.split()
        if len(parts) < 4:
            raise ValueError("Setiap baris pantun harus berisi 4 kata.")
        words.extend(parts[:3])
    b64 = _map_words_to_b64(words)
    try:
        text = from_base64(b64)
    except Exception as e:
        raise ValueError("Pantun tidak valid atau rusak.") from e
    return text
