import tkinter as tk
from tkinter import messagebox
# Import tambahan untuk grafik
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ===== LOGIKA ITERATIF =====
def cari_min_max_iteratif(nilai, nama):
    min_n = max_n = nilai[0]
    nmin = nmax = nama[0]
    for i in range(1, len(nilai)):
        if nilai[i] < min_n:
            min_n, nmin = nilai[i], nama[i]
        if nilai[i] > max_n:
            max_n, nmax = nilai[i], nama[i]
    return min_n, nmin, max_n, nmax

# ===== LOGIKA REKURSIF =====
def cari_min_max_rekursif(nilai, nama, i, min_n, max_n, nmin, nmax):
    if i == len(nilai):
        return min_n, nmin, max_n, nmax
    if nilai[i] < min_n:
        min_n, nmin = nilai[i], nama[i]
    if nilai[i] > max_n:
        max_n, nmax = nilai[i], nama[i]
    return cari_min_max_rekursif(nilai, nama, i + 1, min_n, max_n, nmin, nmax)

# ===== FUNGSI UPDATE GRAFIK =====
def tampilkan_grafik(n_size):
    # Menghapus grafik lama jika ada
    for widget in frame_grafik.winfo_children():
        widget.destroy()

    # Simulasi data operasi seperti di gambar (Iterative vs Recursive)
    # Biasanya Iteratif = n, Rekursif sedikit di atasnya karena overhead stack
    x = [0, n_size // 4, n_size // 2, n_size]
    y_iterative = [i * 2 for i in x] 
    y_recursive = [i * 2.2 for i in x] # Rekursif dibuat sedikit lebih tinggi sesuai gambar

    fig, ax = plt.subplots(figsize=(4, 3), dpi=80)
    fig.patch.set_facecolor('#1e1e2e') # Menyesuaikan warna background GUI
    ax.set_facecolor('#313244')

    ax.plot(x, y_iterative, label='Iterative', marker='o', color='#89b4fa')
    ax.plot(x, y_recursive, label='Recursive', marker='s', color='#fab387')

    ax.set_title("Performance Comparison", color='white', fontsize=10)
    ax.tick_params(colors='white', labelsize=8)
    ax.legend(fontsize=8)
    ax.grid(True, linestyle='--', alpha=0.5)

    # Memasukkan grafik ke Tkinter
    canvas = FigureCanvasTkAgg(fig, master=frame_grafik)
    canvas.draw()
    canvas.get_tk_widget().pack()

# ===== ACTION BUTTON =====
def hitung():
    try:
        nama = entry_nama.get().split()
        nilai = list(map(int, entry_nilai.get().split()))

        if len(nama) != len(nilai):
            raise ValueError("Jumlah nama dan nilai harus sama!")

        mi, nmi, ma, nma = cari_min_max_iteratif(nilai, nama)
        mr, nmr, mar, nmar = cari_min_max_rekursif(
            nilai, nama, 1, nilai[0], nilai[0], nama[0], nama[0]
        )

        hasil.config(text=
            f"=== HASIL ===\n"
            f"Min : {mi} ({nmi})\n"
            f"Max : {ma} ({nma})"
        )
        
        # Panggil fungsi grafik berdasarkan jumlah data (n)
        tampilkan_grafik(len(nilai) * 100) # dikali 100 hanya untuk simulasi skala grafik

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ===== GUI =====
root = tk.Tk()
root.title("Perbandingan Iteratif & Rekursif")
root.geometry("500x700") # Ukuran ditambah agar muat grafik
root.configure(bg="#1e1e2e")

tk.Label(root, text="Program Min & Max Nilai UAS", bg="#1e1e2e", fg="#f5c2e7", font=("Segoe UI", 15, "bold")).pack(pady=10)

# INPUT FRAME
frame = tk.Frame(root, bg="#313244")
frame.pack(padx=20, pady=5, fill="x")

tk.Label(frame, text="Nama Mahasiswa (pisah spasi)", bg="#313244", fg="#cdd6f4").pack()
entry_nama = tk.Entry(frame, width=45, bg="#1e1e2e", fg="#cdd6f4", insertbackground="white")
entry_nama.pack(pady=5)

tk.Label(frame, text="Nilai UAS (pisah spasi)", bg="#313244", fg="#cdd6f4").pack()
entry_nilai = tk.Entry(frame, width=45, bg="#1e1e2e", fg="#cdd6f4", insertbackground="white")
entry_nilai.pack(pady=5)

btn = tk.Button(root, text="Hitung & Lihat Grafik", bg="#89b4fa", fg="black", font=("Segoe UI", 10, "bold"), command=hitung)
btn.pack(pady=10)

hasil = tk.Label(root, text="", bg="#11111b", fg="#a6e3a1", font=("Consolas", 10), padx=10, pady=5)
hasil.pack(padx=20, fill="x")

# ===== FRAME UNTUK GRAFIK =====
frame_grafik = tk.Frame(root, bg="#1e1e2e")
frame_grafik.pack(pady=10, fill="both", expand=True)

root.mainloop()