# tests/test_roundtrip.py
import unittest
from src.crypto import caesar_encrypt, caesar_decrypt, vigenere_encrypt, vigenere_decrypt
from src.pantun import encode_to_pantun, decode_from_pantun

SAMPLES = [
    "Halo Dunia!",
    "Coba 123, spasi  dua  dan tanda baca...",
    "Emoji 😀👍🏽🇮🇩 dan huruf Besar/KECIL",
    "Multiline:\nBaris 2\nBaris 3",
    ""
]

class TestCrypto(unittest.TestCase):
    def test_caesar(self):
        for s in SAMPLES:
            c = caesar_encrypt(s, 7)
            p = caesar_decrypt(c, 7)
            self.assertEqual(p, s)

    def test_vigenere(self):
        for s in SAMPLES:
            c = vigenere_encrypt(s, "KunciRahasia")
            p = vigenere_decrypt(c, "KunciRahasia")
            self.assertEqual(p, s)

    def test_pantun_roundtrip(self):
        for s in SAMPLES:
            pant = encode_to_pantun(s)
            back = decode_from_pantun(pant)
            self.assertEqual(back, s)

    def test_combo_vigenere_pantun(self):
        for s in SAMPLES:
            c = vigenere_encrypt(s, "MerahPutih")
            pant = encode_to_pantun(c)
            c2 = decode_from_pantun(pant)
            p = vigenere_decrypt(c2, "MerahPutih")
            self.assertEqual(p, s)

if __name__ == "__main__":
    unittest.main()
