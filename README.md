# Pantun Crypto App (Caesar & Vigenère + Pantun 4×4 ABAB)

Aplikasi Python dengan GUI (Tkinter) untuk **enkripsi/dekripsi** menggunakan **Caesar** dan **Vigenère**.
Mendukung **mode Pantun** 4×4 (4 baris × 4 kata) dengan skema rima **a-b-a-b** yang **reversible 100%**.

## Fitur
- Algoritma: Caesar (shift angka) & Vigenère (kunci huruf).
- Menjaga spasi, tanda baca, huruf kapital, dan **emoji/Unicode**.
- Mode Pantun 4×4 ABAB:
  - Payload teks diubah ke **Base64**, tiap karakter dipetakan ke **kata** (kamus Indonesia).
  - Disusun menjadi bait: **4 baris × 4 kata**. **Kata ke-4** setiap baris adalah **kata rima** (A/B/A/B) **tanpa payload** sehingga dapat dihapus saat decoding.
  - Jika data panjang, akan dibuat **beberapa bait** (masing-masing 4×4).
  - Dekode: hapus kata rima → map kata→Base64 → decode → teks asal.
- **Round-trip 100%** (encrypt→decrypt) untuk teks pendek/panjang, multiline, dan karakter non-alfabet.

## Struktur
```
pantun_crypto_app/
├── data/
│   ├── base64_map.json       # peta Base64 <-> kata
│   ├── rima_a.txt            # daftar kata berima A
│   └── rima_b.txt            # daftar kata berima B
├── src/
│   ├── __init__.py
│   ├── crypto.py             # Caesar & Vigenère
│   ├── pantun.py             # Encoder/decoder pantun
│   └── gui.py                # Aplikasi Tkinter
├── tests/
│   └── test_roundtrip.py     # unit tests (unittest)
└── main.py                   # entry point
```

## Menjalankan
1. Pastikan Python 3.9+ terpasang.
2. Buka folder ini di Visual Studio Code.
3. Jalankan:
   ```bash
   python main.py
   ```

## Penggunaan
- Pilih **Mode**: Encrypt / Decrypt.
- Pilih **Algoritma**: Caesar atau Vigenère.
- Isi **kunci**:
  - Caesar: angka shift (mis. 7).
  - Vigenère: kata kunci huruf (mis. MerahPutih).
- Centang **Pantun mode** jika ingin mengubah hasil menjadi pantun 4×4 ABAB (encrypt), atau jika input dekripsi berbentuk pantun.
- Masukkan teks pada panel kiri, klik **Proses**, hasil muncul di panel kanan.
- Tombol **Contoh** mengisi contoh teks dengan emoji dan Pantun mode aktif.

## Catatan Teknis
- **Reversibilitas** pantun: kata ke-4 tiap baris (rima) **tidak membawa payload** dan akan diabaikan saat decode.
- Satu bait membawa **12 kata payload** (3 kata per baris × 4 baris). Untuk data panjang, encoder membuat **beberapa bait**.
- Kamus `base64_map.json` berisi **65** pemetaan (A–Z, a–z, 0–9, `+`, `/`, `=`).
- Algoritma kripto **hanya menggeser huruf A–Z**, karakter lain dibiarkan (spasi, tanda baca, emoji, baris baru tetap).

## Testing
Jalankan unit tests:

```bash
python -m unittest
```
