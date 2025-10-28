
# src/gui.py
from __future__ import annotations

import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText

from .crypto import caesar_encrypt, caesar_decrypt, vigenere_encrypt, vigenere_decrypt
from .pantun import encode_to_pantun, decode_from_pantun

class App(ttk.Frame):
    def __init__(self, master: tk.Tk):
        super().__init__(master, padding=12)
        self.master.title("Enkripsi/Deskripsi + Pantun 4×4 (ABAB)")
        self.grid(sticky="nsew")
        master.columnconfigure(0, weight=1)
        master.rowconfigure(0, weight=1)
        for i in range(4):
            self.columnconfigure(i, weight=1)
        self.rowconfigure(5, weight=1)

        self.mode_var = tk.StringVar(value="encrypt")
        self.alg_var = tk.StringVar(value="Caesar")
        self.pantun_var = tk.BooleanVar(value=False)

        ttk.Label(self, text="Mode:").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(self, text="Encrypt", variable=self.mode_var, value="encrypt").grid(row=0, column=1, sticky="w")
        ttk.Radiobutton(self, text="Decrypt", variable=self.mode_var, value="decrypt").grid(row=0, column=2, sticky="w")

        ttk.Label(self, text="Algoritma:").grid(row=1, column=0, sticky="w")
        self.alg_combo = ttk.Combobox(self, textvariable=self.alg_var, values=["Caesar", "Vigenere"], state="readonly")
        self.alg_combo.grid(row=1, column=1, sticky="we")

        self.key_label = ttk.Label(self, text="Kunci (shift angka utk Caesar / kata utk Vigenere):")
        self.key_label.grid(row=2, column=0, columnspan=2, sticky="w")
        self.key_entry = ttk.Entry(self)
        self.key_entry.grid(row=2, column=2, columnspan=2, sticky="we")

        self.pantun_check = ttk.Checkbutton(self, text="Pantun mode (4×4, rima a-b-a-b)", variable=self.pantun_var)
        self.pantun_check.grid(row=3, column=0, columnspan=2, sticky="w")

        ttk.Label(self, text="Plaintext / Ciphertext:").grid(row=4, column=0, sticky="w")
        self.input_text = ScrolledText(self, height=12, wrap="word")
        self.input_text.grid(row=5, column=0, columnspan=2, sticky="nsew", padx=(0, 6))

        ttk.Label(self, text="Output:").grid(row=4, column=2, sticky="w")
        self.output_text = ScrolledText(self, height=12, wrap="word")
        self.output_text.grid(row=5, column=2, columnspan=2, sticky="nsew")

        btns = ttk.Frame(self)
        btns.grid(row=6, column=0, columnspan=4, sticky="we", pady=(8,0))
        for i in range(5):
            btns.columnconfigure(i, weight=1)

        ttk.Button(btns, text="Proses", command=self.on_process).grid(row=0, column=0, sticky="we")
        ttk.Button(btns, text="Salin Output", command=self.copy_output).grid(row=0, column=1, sticky="we")
        ttk.Button(btns, text="Bersihkan", command=self.clear_all).grid(row=0, column=2, sticky="we")
        ttk.Button(btns, text="Contoh", command=self.fill_example).grid(row=0, column=3, sticky="we")
        ttk.Button(btns, text="Tentang", command=self.show_about).grid(row=0, column=4, sticky="we")

    def _get_shift(self, s: str) -> int:
        try:
            return int(s) % 26
        except Exception:
            raise ValueError("Untuk Caesar, masukkan shift berupa angka.")

    def on_process(self):
        text = self.input_text.get("1.0", "end-1c")
        alg = self.alg_var.get()
        mode = self.mode_var.get()
        key = self.key_entry.get().strip()
        use_pantun = self.pantun_var.get()

        try:
            if mode == "encrypt":
                if alg == "Caesar":
                    shift = self._get_shift(key or "0")
                    cipher = caesar_encrypt(text, shift)
                else:
                    if not key:
                        raise ValueError("Kunci Vigenere wajib diisi.")
                    cipher = vigenere_encrypt(text, key)
                out = encode_to_pantun(cipher) if use_pantun else cipher
            else:
                cipher = decode_from_pantun(text) if use_pantun else text
                if alg == "Caesar":
                    shift = self._get_shift(key or "0")
                    out = caesar_decrypt(cipher, shift)
                else:
                    if not key:
                        raise ValueError("Kunci Vigenere wajib diisi.")
                    out = vigenere_decrypt(cipher, key)

            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", out)
        except Exception as e:
            messagebox.showerror("Kesalahan", str(e))

    def copy_output(self):
        data = self.output_text.get("1.0", "end-1c")
        self.master.clipboard_clear()
        self.master.clipboard_append(data)
        messagebox.showinfo("Salin Output", "Output telah disalin ke clipboard.")

    def clear_all(self):
        self.input_text.delete("1.0", "end")
        self.output_text.delete("1.0", "end")

    def fill_example(self):
        self.mode_var.set("encrypt")
        self.alg_var.set("Vigenere")
        self.key_entry.delete(0, "end")
        self.key_entry.insert(0, "kunciRahasia")
        example = "Halo, dunia! Ini contoh teks 🇮🇩 dengan emoji 😊 dan baris baru.\nBaris kedua."
        self.input_text.delete("1.0", "end")
        self.input_text.insert("1.0", example)
        self.pantun_var.set(True)

    def show_about(self):
        messagebox.showinfo(
            "Tentang",
            "Aplikasi enkripsi/dekripsi Caesar & Vigenère dengan mode Pantun 4×4 (ABAB), "
            "mendukung Unicode/emoji, spasi, tanda baca, dan huruf kapital. Round-trip 100%."
            "dibuat oleh Akbar & Pating UNHAN RI."
        )

def run():
    root = tk.Tk()
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except Exception:
        pass
    app = App(root)
    root.minsize(900, 520)
    root.mainloop()

if __name__ == "__main__":
    run()
