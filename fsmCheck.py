import tkinter as tk
from tkinter import font

class FSMApp:
    def __init__(self, root):
        self.root = root
        self.root.title("FSM Validator: Deteksi Substring & Akhiran")
        self.root.geometry("600x550")
        self.root.configure(bg="#F0F8FF")

        self.transitions = {
            'S': {'0': 'A', '1': 'B'},
            'A': {'0': 'C', '1': 'B'},
            'B': {'0': 'A', '1': 'B'},
            'C': {'0': 'C', '1': 'C'}
        }
        self.start_state = 'S'
        self.accept_states = {'B'}

        self.setup_ui()

    def setup_ui(self):
        #  HEADER 
        header_frame = tk.Frame(self.root, bg="#005B96", pady=15)
        header_frame.pack(fill=tk.X)
        tk.Label(header_frame, text="⚙️ FSM String Validator ⚙️", 
                 font=("Segoe UI", 16, "bold"), bg="#005B96", fg="white").pack()
        tk.Label(header_frame, text="L = { x ∈ (0+1)+ | Akhiran 1 & Tanpa Substring '00' }", 
                 font=("Segoe UI", 10), bg="#005B96", fg="#D9EAF7").pack()

        # AREA INPUT
        input_frame = tk.Frame(self.root, bg="#F0F8FF")
        input_frame.pack(pady=25)
        
        tk.Label(input_frame, text="Masukkan String (Hanya angka 0 dan 1):", 
                 font=("Segoe UI", 12, "bold"), bg="#F0F8FF", fg="#003366").pack()
        
        self.entry_string = tk.Entry(input_frame, font=("Consolas", 16), width=25, 
                                     justify="center", relief="solid", bd=1)
        self.entry_string.pack(pady=10)
        # Izinkan menekan tombol 'Enter' di keyboard untuk mengecek
        self.root.bind('<Return>', lambda event: self.check_string())

        #  TOMBOL 
        btn_frame = tk.Frame(self.root, bg="#F0F8FF")
        btn_frame.pack()

        self.check_btn = tk.Button(btn_frame, text="🔍 Cek Keanggotaan", command=self.check_string, 
                                   bg="#007BFF", fg="white", font=("Segoe UI", 11, "bold"), 
                                   relief="flat", padx=15, pady=8, cursor="hand2")
        self.check_btn.pack(side=tk.LEFT, padx=10)
        self.check_btn.bind("<Enter>", lambda e: self.check_btn.config(bg="#0056b3"))
        self.check_btn.bind("<Leave>", lambda e: self.check_btn.config(bg="#007BFF"))
        
        self.clear_btn = tk.Button(btn_frame, text="🗑 Bersihkan", command=self.clear_ui, 
                                   bg="#83B9FF", fg="white", font=("Segoe UI", 11, "bold"), 
                                   relief="flat", padx=15, pady=8, cursor="hand2")
        self.clear_btn.pack(side=tk.LEFT, padx=10)
        self.clear_btn.bind("<Enter>", lambda e: self.clear_btn.config(bg="#5C9CE6"))
        self.clear_btn.bind("<Leave>", lambda e: self.clear_btn.config(bg="#83B9FF"))

        #  AREA OUTPUT 
        self.result_label = tk.Label(self.root, text="", font=("Segoe UI", 18, "bold"), bg="#F0F8FF")
        self.result_label.pack(pady=(20, 5))

        trace_frame = tk.Frame(self.root, bg="#F0F8FF")
        trace_frame.pack(pady=5)

        tk.Label(trace_frame, text="Jejak Transisi (Trace):", font=("Segoe UI", 10), bg="#F0F8FF", fg="#555").pack(anchor=tk.W, padx=40)
        
        self.trace_text = tk.Text(trace_frame, height=8, width=50, font=("Consolas", 11), 
                                  bg="#FAFAFA", fg="#333", relief="solid", bd=1, padx=10, pady=10)
        self.trace_text.pack(padx=40, pady=5)
        self.trace_text.config(state=tk.DISABLED)

    def clear_ui(self):
        self.entry_string.delete(0, tk.END)
        self.result_label.config(text="")
        self.trace_text.config(state=tk.NORMAL)
        self.trace_text.delete("1.0", tk.END)
        self.trace_text.config(state=tk.DISABLED)

    def check_string(self):
        input_str = self.entry_string.get().strip()
        
        self.trace_text.config(state=tk.NORMAL)
        self.trace_text.delete("1.0", tk.END)

        # Validasi jika input kosong
        if not input_str:
            self.result_label.config(text="⚠ String Kosong!", fg="#FF8C00")
            self.trace_text.insert(tk.END, "Mesin tidak berjalan. Harap masukkan string.")
            self.trace_text.config(state=tk.DISABLED)
            return

        current_state = self.start_state
        trace_output = f"State Awal : [ {current_state} ]\n"
        trace_output += "-" * 30 + "\n"

        # Proses karakter satu per satu
        for char in input_str:
            if char not in ['0', '1']:
                self.result_label.config(text="⚠ Input Tidak Valid!", fg="#FF8C00")
                trace_output += f"\nKarakter '{char}' tidak dikenali alphabet (0,1)."
                self.trace_text.insert(tk.END, trace_output)
                self.trace_text.config(state=tk.DISABLED)
                return
            
            # Cari state tujuan berikutnya berdasarkan state saat ini dan input karakter
            next_state = self.transitions[current_state][char]
            trace_output += f"Baca '{char}'   --> Pindah ke [ {next_state} ]\n"
            current_state = next_state

        trace_output += "-" * 30 + "\n"
        trace_output += f"State Akhir: [ {current_state} ]\n"

        # Tampilkan trace
        self.trace_text.insert(tk.END, trace_output)
        self.trace_text.config(state=tk.DISABLED)

        # Cek apakah state akhir adalah bagian dari accept_states (B)
        if current_state in self.accept_states:
            self.result_label.config(text="✅ ACCEPTED (Diterima)", fg="#28a745")
        else:
            self.result_label.config(text="❌ REJECTED (Ditolak)", fg="#dc3545")

if __name__ == "__main__":
    root = tk.Tk()
    app = FSMApp(root)
    root.mainloop()