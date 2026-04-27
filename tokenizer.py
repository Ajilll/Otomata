import tkinter as tk
from tkinter import scrolledtext, font
import re
import keyword

class LexiBlueApp:
    def __init__(self, root):
        self.root = root
        self.root.title("LexiBlue: Smart Code Tokenizer")
        self.root.geometry("850x700")
        self.root.configure(bg="#F0F8FF")
        
        self.root.columnconfigure(0, weight=1)
        
        #  HEADER 
        header_frame = tk.Frame(root, bg="#005B96", pady=15)
        header_frame.pack(fill=tk.X)
        tk.Label(header_frame, text="✨ Smart Code Tokenizer ✨", 
                 font=("Segoe UI", 18, "bold"), bg="#005B96", fg="white").pack()
        tk.Label(header_frame, text="Tugas Praktikum #1 - Tokenisasi Kode Program", 
                 font=("Segoe UI", 10), bg="#005B96", fg="#D9EAF7").pack()

        #  FONT 
        self.custom_font = font.Font(family="Consolas", size=11)
        self.label_font = font.Font(family="Segoe UI", size=12, weight="bold")

        #  BAGIAN INPUT 
        input_frame = tk.Frame(root, bg="#F0F8FF")
        input_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(15, 5))
        
        tk.Label(input_frame, text="📝 Masukkan Kode Program:", font=self.label_font, bg="#F0F8FF", fg="#003366").pack(anchor=tk.W, pady=(0, 5))
        
        # Textbox Input
        self.input_text = scrolledtext.ScrolledText(input_frame, height=10, font=self.custom_font, 
                                                    bg="white", fg="#002244", relief="solid", borderwidth=1, highlightthickness=1, highlightcolor="#007BFF")
        self.input_text.pack(fill=tk.BOTH, expand=True)

        #  TOMBOL 
        self.btn_frame = tk.Frame(root, bg="#F0F8FF")
        self.btn_frame.pack(pady=10)
        
        # Tombol Proses
        self.process_btn = tk.Button(self.btn_frame, text="🔍 Proses Token", command=self.analyze, 
                                     bg="#007BFF", fg="white", font=("Segoe UI", 11, "bold"), 
                                     relief="flat", padx=20, pady=8, cursor="hand2")
        self.process_btn.pack(side=tk.LEFT, padx=10)
        self.process_btn.bind("<Enter>", lambda e: self.process_btn.config(bg="#0056b3")) # Hover effect
        self.process_btn.bind("<Leave>", lambda e: self.process_btn.config(bg="#007BFF"))
        
        # Tombol Bersihkan
        self.clear_btn = tk.Button(self.btn_frame, text="🗑 Bersihkan", command=self.clear_text, 
                                   bg="#83B9FF", fg="white", font=("Segoe UI", 11, "bold"), 
                                   relief="flat", padx=20, pady=8, cursor="hand2")
        self.clear_btn.pack(side=tk.LEFT, padx=10)
        self.clear_btn.bind("<Enter>", lambda e: self.clear_btn.config(bg="#5C9CE6")) # Hover effect
        self.clear_btn.bind("<Leave>", lambda e: self.clear_btn.config(bg="#83B9FF"))

        #  BAGIAN OUTPUT 
        output_frame = tk.Frame(root, bg="#F0F8FF")
        output_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(5, 15))

        tk.Label(output_frame, text="📊 Hasil Pengelompokan:", font=self.label_font, bg="#F0F8FF", fg="#003366").pack(anchor=tk.W, pady=(0, 5))
        
        self.output_text = scrolledtext.ScrolledText(output_frame, height=10, font=self.custom_font, 
                                                     bg="#FAFAFA", fg="#003366", relief="solid", borderwidth=1)
        self.output_text.pack(fill=tk.BOTH, expand=True)
        self.output_text.config(state=tk.DISABLED)

        # Status Bar
        self.status_var = tk.StringVar()
        self.status_var.set("Siap digunakan. Menunggu input...")
        status_bar = tk.Label(root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W, bg="#005B96", fg="white", font=("Segoe UI", 9))
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def clear_text(self):
        self.input_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.status_var.set("Layar dibersihkan. Menunggu input...")

    def analyze(self):
        code = self.input_text.get("1.0", tk.END).strip()
        if not code:
            self.status_var.set("⚠ Kode program kosong! Silakan masukkan kode terlebih dahulu.")
            return

        self.status_var.set("Memproses token...")
        self.root.update()

        tokens = self.tokenize_code(code)
        
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete("1.0", tk.END)
        
        # Konfigurasi Tag untuk warna di dalam output textbox
        self.output_text.tag_config("header", font=("Segoe UI", 11, "bold"), foreground="#005B96", spacing1=5, spacing3=2)
        self.output_text.tag_config("content", font=("Consolas", 11), foreground="#333333")
        self.output_text.tag_config("empty", font=("Consolas", 11, "italic"), foreground="#999999")

        total_tokens = 0
        for category, items in tokens.items():
            self.output_text.insert(tk.END, f"► {category}\n", "header")
            if items:
                unique_items = list(dict.fromkeys(items)) # Hapus duplikat
                total_tokens += len(unique_items)
                self.output_text.insert(tk.END, "  " + ", ".join(unique_items) + "\n\n", "content")
            else:
                self.output_text.insert(tk.END, "  (Tidak ada token ditemukan)\n\n", "empty")
                
        self.output_text.config(state=tk.DISABLED)
        self.status_var.set(f"✅ Selesai! Ditemukan {total_tokens} jenis token unik dari kode.")

    def tokenize_code(self, code):
        results = {
            'A. Reserve Words (Kata Kunci)': [],
            'B. Simbol dan Tanda Baca': [],
            'C. Variabel (Identifier)': [],
            'D. Kalimat Matematika (Operator & Angka)': []
        }
        
        token_specification = [
            ('NUMBER',      r'\d+(\.\d*)?'),                              
            ('OPERATOR',    r'[+\-*/%<>=!&|^~]+'),                        
            ('STRING',      r'\"[^\"]*\"|\'[^\']*\''),                    
            ('IDENTIFIER',  r'[A-Za-z_][A-Za-z0-9_]*'),                   
            ('SYMBOL',      r'[{}()\[\],;:.\\]'),                         
            ('SKIP',        r'[ \t\n\r]+'),                               
            ('MISMATCH',    r'.'),                                        
        ]
        
        tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
        reserve_words_list = keyword.kwlist + ['print', 'int', 'float', 'str', 'bool', 'true', 'false', 'null']
        
        for mo in re.finditer(tok_regex, code):
            kind = mo.lastgroup
            value = mo.group()
            
            if kind == 'IDENTIFIER':
                if value.lower() in reserve_words_list: # Gunakan .lower() agar case-insensitive untuk keyword tertentu
                    results['A. Reserve Words (Kata Kunci)'].append(value)
                else:
                    results['C. Variabel (Identifier)'].append(value)
            elif kind == 'NUMBER' or kind == 'OPERATOR':
                results['D. Kalimat Matematika (Operator & Angka)'].append(value)
            elif kind == 'SYMBOL':
                results['B. Simbol dan Tanda Baca'].append(value)
            elif kind == 'SKIP' or kind == 'MISMATCH' or kind == 'STRING':
                continue
                
        return results

if __name__ == "__main__":
    root = tk.Tk()
    app = LexiBlueApp(root)
    root.mainloop()