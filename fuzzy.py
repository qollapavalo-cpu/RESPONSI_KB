import customtkinter as ctk

class FuzzyLaundryApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Smart Laundry Fuzzy Controller")
        self.geometry("400x450")

        # Input UI
        ctk.CTkLabel(self, text="Sistem Fuzzy: Durasi Pengeringan", font=("Arial", 16, "bold")).pack(pady=20)
        
        self.berat_slider = ctk.CTkSlider(self, from_=0, to=10, number_of_steps=10)
        self.berat_slider.pack(pady=10)
        self.berat_label = ctk.CTkLabel(self, text="Berat Pakaian (0-10 kg): 5 kg")
        self.berat_label.pack()

        self.lembap_slider = ctk.CTkSlider(self, from_=0, to=100, number_of_steps=100)
        self.lembap_slider.pack(pady=10)
        self.lembap_label = ctk.CTkLabel(self, text="Kelembapan (0-100 %): 50 %")
        self.lembap_label.pack()

        # Tombol Hitung
        ctk.CTkButton(self, text="Hitung Durasi", command=self.calculate_fuzzy).pack(pady=20)
        
        self.result_label = ctk.CTkLabel(self, text="Hasil: -", font=("Arial", 14, "bold"), text_color="#00FF00")
        self.result_label.pack()

        # Update labels on drag
        self.berat_slider.configure(command=lambda v: self.berat_label.configure(text=f"Berat Pakaian: {int(v)} kg"))
        self.lembap_slider.configure(command=lambda v: self.lembap_label.configure(text=f"Kelembapan: {int(v)} %"))

    def get_membership(self, value, min_val, mid_val, max_val):
        """Fungsi Segitiga Sederhana untuk Fuzzification"""
        if value <= min_val or value >= max_val: return 0
        if min_val < value <= mid_val: return (value - min_val) / (mid_val - min_val)
        return (max_val - value) / (max_val - mid_val)

    def calculate_fuzzy(self):
        berat = self.berat_slider.get()
        lembap = self.lembap_slider.get()

        # Fuzzification
        berat_sedikit = self.get_membership(berat, 0, 0, 6)
        berat_banyak = self.get_membership(berat, 4, 10, 10)
        
        lembap_kering = self.get_membership(lembap, 0, 0, 60)
        lembap_basah = self.get_membership(lembap, 40, 100, 100)

        # Inference Rules (Min-Max)
        # Rule 1: Jika Berat Sedikit DAN Lembap Kering -> Durasi Cepat
        rule1 = min(berat_sedikit, lembap_kering)
        # Rule 2: Jika Berat Banyak ATAU Lembap Basah -> Durasi Lama
        rule2 = max(berat_banyak, lembap_basah)

        # Defuzzification (Centroid Sederhana - Weighted Average)
        # Cepat (mean 30 min), Lama (mean 90 min)
        durasi = ((rule1 * 30) + (rule2 * 90)) / (rule1 + rule2 + 1e-9)
        
        self.result_label.configure(text=f"Hasil: {durasi:.2f} Menit")

if __name__ == "__main__":
    app = FuzzyLaundryApp()
    app.mainloop()