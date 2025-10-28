
# src/crypto.py
from __future__ import annotations

import string

ALPHABET = string.ascii_lowercase

def _shift_char_caesar(ch: str, shift: int) -> str:
    if ch.isalpha():
        is_upper = ch.isupper()
        idx = ALPHABET.index(ch.lower())
        shifted = ALPHABET[(idx + shift) % 26]
        return shifted.upper() if is_upper else shifted
    return ch

def caesar_encrypt(text: str, shift: int) -> str:
    return "".join(_shift_char_caesar(ch, shift) for ch in text)

def caesar_decrypt(text: str, shift: int) -> str:
    return "".join(_shift_char_caesar(ch, -shift) for ch in text)

def _shift_char_vigenere(ch: str, k: str, encrypt: bool) -> str:
    if not ch.isalpha():
        return ch
    is_upper = ch.isupper()
    ch_val = ord(ch.upper()) - ord('A')
    k_val = ord(k.upper()) - ord('A')
    res = (ch_val + k_val) % 26 if encrypt else (ch_val - k_val) % 26
    out = chr(res + (ord('A') if is_upper else ord('a')))
    return out

def vigenere(text: str, key: str, encrypt: bool = True) -> str:
    if not key or not any(c.isalpha() for c in key):
        raise ValueError("Kunci Vigenère harus berisi huruf (A-Z).")
    key_letters = [c for c in key if c.isalpha()]
    out = []
    j = 0
    for ch in text:
        if ch.isalpha():
            k = key_letters[j % len(key_letters)]
            out.append(_shift_char_vigenere(ch, k, encrypt))
            j += 1
        else:
            out.append(ch)
    return "".join(out)

def vigenere_encrypt(text: str, key: str) -> str:
    return vigenere(text, key, True)

def vigenere_decrypt(text: str, key: str) -> str:
    return vigenere(text, key, False)
