import customtkinter as ctk

# 1. Knowledge Base (Aturan Pakar)
# Format: { gejala_list: "solusi" }
knowledge_base = {
    tuple(sorted(["mesin_tidak_berputar", "suara_dengung"])): "Kemungkinan Kapasitor Motor Rusak",
    tuple(sorted(["air_tidak_mengalir", "error_e1"])): "Kemungkinan Inlet Valve Tersumbat atau Rusak",
    tuple(sorted(["mesin_getar_keras", "suara_berisik"])): "Kemungkinan Shockbreaker atau Bearing Drum Aus",
    tuple(sorted(["mesin_tidak_nyala", "indikator_mati"])): "Kemungkinan Kabel Power Putus atau Sekring Putus",
}

class ExpertSystemApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Expert System: Diagnosa Mesin Cuci")
        self.geometry("400x500")

        # UI Elements
        self.label = ctk.CTkLabel(self, text="Pilih Gejala yang Terjadi:", font=("Arial", 16, "bold"))
        self.label.pack(pady=20)

        # Checkboxes untuk gejala
        self.gejala_vars = {
            "mesin_tidak_berputar": ctk.BooleanVar(),
            "suara_dengung": ctk.BooleanVar(),
            "air_tidak_mengalir": ctk.BooleanVar(),
            "error_e1": ctk.BooleanVar(),
            "mesin_getar_keras": ctk.BooleanVar(),
            "suara_berisik": ctk.BooleanVar(),
            "mesin_tidak_nyala": ctk.BooleanVar(),
            "indikator_mati": ctk.BooleanVar(),
        }

        for gejala, var in self.gejala_vars.items():
            ctk.CTkCheckBox(self, text=gejala.replace("_", " ").title(), variable=var).pack(anchor="w", padx=40, pady=2)

        # Button
        self.btn_diagnosa = ctk.CTkButton(self, text="Diagnosa", command=self.diagnosa)
        self.btn_diagnosa.pack(pady=30)

        # Result Label
        self.result_label = ctk.CTkLabel(self, text="Hasil: -", font=("Arial", 14), text_color="#FFCC00")
        self.result_label.pack()

    def diagnosa(self):
        # Ambil gejala yang dicentang
        user_gejala = [g for g, var in self.gejala_vars.items() if var.get()]
        user_gejala.sort()
        
        # Cek ke knowledge base
        hasil = knowledge_base.get(tuple(user_gejala), "Gejala tidak dikenali atau terlalu spesifik.")
        self.result_label.configure(text=f"Hasil: {hasil}")

if __name__ == "__main__":
    app = ExpertSystemApp()
    app.mainloop()