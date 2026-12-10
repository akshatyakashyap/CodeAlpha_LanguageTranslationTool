"""CodeAlpha Task 1 - Language Translation Tool (Tkinter GUI)."""
import threading
import tkinter as tk
from tkinter import messagebox, ttk

import speech
import translator

AUTO_LABEL = "auto detect"


class TranslatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Language Translation Tool - CodeAlpha")
        self.geometry("760x560")
        self.minsize(640, 480)

        self.languages = {}  # name -> code
        self._build_ui()
        self._load_languages()

    # ---------- UI ----------
    def _build_ui(self):
        pad = {"padx": 12, "pady": 6}
        ttk.Label(self, text="Language Translation Tool",
                  font=("Segoe UI", 16, "bold")).pack(**pad)

        bar = ttk.Frame(self)
        bar.pack(fill="x", **pad)
        ttk.Label(bar, text="From:").pack(side="left")
        self.src_var = tk.StringVar(value=AUTO_LABEL)
        self.src_box = ttk.Combobox(bar, textvariable=self.src_var, state="readonly", width=22)
        self.src_box.pack(side="left", padx=6)
        ttk.Button(bar, text="⇄", width=3, command=self.swap).pack(side="left", padx=4)
        ttk.Label(bar, text="To:").pack(side="left")
        self.tgt_var = tk.StringVar(value="hindi")
        self.tgt_box = ttk.Combobox(bar, textvariable=self.tgt_var, state="readonly", width=22)
        self.tgt_box.pack(side="left", padx=6)

        ttk.Label(self, text="Enter text:").pack(anchor="w", padx=12)
        self.input_txt = tk.Text(self, height=8, wrap="word", font=("Segoe UI", 11))
        self.input_txt.pack(fill="both", expand=True, padx=12, pady=4)

        btns = ttk.Frame(self)
        btns.pack(fill="x", **pad)
        self.tr_btn = ttk.Button(btns, text="Translate", command=self.translate)
        self.tr_btn.pack(side="left")
        ttk.Button(btns, text="Clear", command=self.clear).pack(side="left", padx=6)

        ttk.Label(self, text="Translation:").pack(anchor="w", padx=12)
        self.output_txt = tk.Text(self, height=8, wrap="word", font=("Segoe UI", 11),
                                  state="disabled", background="#f4f6fb")
        self.output_txt.pack(fill="both", expand=True, padx=12, pady=4)

        out_btns = ttk.Frame(self)
        out_btns.pack(fill="x", **pad)
        ttk.Button(out_btns, text="Copy", command=self.copy).pack(side="left")
        ttk.Button(out_btns, text="🔊 Speak", command=self.speak).pack(side="left", padx=6)

        self.status = tk.StringVar(value="Loading languages...")
        ttk.Label(self, textvariable=self.status, relief="sunken", anchor="w").pack(fill="x", side="bottom")

    # ---------- helpers ----------
    def _load_languages(self):
        def work():
            try:
                langs = translator.get_languages()
                self.after(0, lambda: self._set_languages(langs))
            except Exception as exc:
                self.after(0, lambda: self.status.set(f"Could not load languages: {exc}"))
        threading.Thread(target=work, daemon=True).start()

    def _set_languages(self, langs):
        self.languages = langs
        names = sorted(langs)
        self.src_box["values"] = [AUTO_LABEL] + names
        self.tgt_box["values"] = names
        if self.tgt_var.get() not in langs:
            self.tgt_var.set("english")
        self.status.set("Ready")

    def _code(self, name):
        return translator.AUTO if name == AUTO_LABEL else self.languages.get(name)

    def _set_output(self, text):
        self.output_txt.config(state="normal")
        self.output_txt.delete("1.0", "end")
        self.output_txt.insert("1.0", text)
        self.output_txt.config(state="disabled")

    def _get_output(self):
        return self.output_txt.get("1.0", "end").strip()

    # ---------- actions ----------
    def translate(self):
        if not self.languages:
            messagebox.showwarning("Please wait", "Languages are still loading (check your internet).")
            return
        text = self.input_txt.get("1.0", "end")
        src, tgt = self._code(self.src_var.get()), self._code(self.tgt_var.get())
        self.tr_btn.config(state="disabled")
        self.status.set("Translating...")

        def work():
            try:
                result = translator.translate_text(text, src, tgt)
                self.after(0, lambda: self._done(result))
            except Exception as exc:
                self.after(0, lambda: self._fail(str(exc)))
        threading.Thread(target=work, daemon=True).start()

    def _done(self, result):
        self._set_output(result)
        self.status.set("Done")
        self.tr_btn.config(state="normal")

    def _fail(self, msg):
        self.status.set("Error")
        self.tr_btn.config(state="normal")
        messagebox.showerror("Error", msg)

    def swap(self):
        src, tgt = self.src_var.get(), self.tgt_var.get()
        if src == AUTO_LABEL:
            return
        self.src_var.set(tgt)
        self.tgt_var.set(src)
        out = self._get_output()
        if out:
            self.input_txt.delete("1.0", "end")
            self.input_txt.insert("1.0", out)
            self._set_output("")

    def clear(self):
        self.input_txt.delete("1.0", "end")
        self._set_output("")
        self.status.set("Ready")

    def copy(self):
        out = self._get_output()
        if not out:
            return
        self.clipboard_clear()
        self.clipboard_append(out)
        self.status.set("Copied to clipboard")

    def speak(self):
        out = self._get_output()
        code = self._code(self.tgt_var.get())
        if not out:
            return
        self.status.set("Generating speech...")

        def work():
            try:
                speech.speak(out, code)
                self.after(0, lambda: self.status.set("Playing audio"))
            except Exception as exc:
                self.after(0, lambda: self._fail(str(exc)))
        threading.Thread(target=work, daemon=True).start()


if __name__ == "__main__":
    TranslatorApp().mainloop()
