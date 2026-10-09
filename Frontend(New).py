import tkinter as tk
from tkinter import messagebox, ttk

import Backend


# Function Refresh
def muat_tabel_gui():
    # 1. Bersihkan tabel Treeview lama
    for item in list_kontak.get_children():
        list_kontak.delete(item)

    # 2. Panggil fungsi backend DENGAN tanda kurung ()
    data_kontak = Backend.muat_kontak()

    # 3. Masukkan data hasil query SQLite3 ke Treeview
    for kontak in data_kontak:
        # kontak berisi tuple: (ID, Nama, Nomor)
        # Ambil Nama (index 1) dan Nomor (index 2) untuk ditampilkan
        list_kontak.insert("", tk.END, iid=kontak[0], values=(kontak[1], kontak[2]))


# Window
window = tk.Tk()
window.title("Kontakku V0.1")
window.geometry("600x400")
window.resizable(False, False)
window.columnconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
# Frame
frame_kanan = ttk.Frame(window)
frame_kanan.grid(row=0, column=1, sticky="nsew")
frame_kanan.rowconfigure(0, weight=1)
frame_kanan.columnconfigure(0, weight=1)
frame_kiri = ttk.Frame(window)
frame_kiri.grid(row=0, column=0, sticky="nsew")
# Label
label_nama = ttk.Label(frame_kiri, text="Nama")
label_nama.grid(row=0, column=0)
label_nomor = ttk.Label(frame_kiri, text="Nomor")
label_nomor.grid(row=2, column=0)
# Entry
input_nama = ttk.Entry(frame_kiri)
input_nama.grid(row=1, column=0, pady=5, padx=10)
input_nomor = ttk.Entry(frame_kiri)
input_nomor.grid(row=3, column=0, pady=5, padx=10)
input_cari = ttk.Entry(frame_kanan)
input_cari.grid(row=0, column=0, pady=5, padx=10)
# Treeview
list_kontak = ttk.Treeview(frame_kanan, columns=("Nama", "Nomor"))
list_kontak.heading("Nama", text="Nama Kontak")
list_kontak.heading("Nomor", text="Nomor Kontak")
list_kontak.grid(row=1, column=0, columnspan=3, padx=10, pady=10)
list_kontak.column("#0", width=0, stretch=False)
list_kontak.column("Nama", width=150)
list_kontak.column("Nomor", width=150)


# Function Tambahkan Kontak
def tambah_kontak_gui():
    nama = input_nama.get()
    nomor = input_nomor.get()

    if nama == "" or nomor == "":
        messagebox.showerror(title="Error", message="Harus di Isi")
        return

    respon = Backend.tambah_kontak(nama, nomor)

    if respon == "Kontak Berhasil dimasukkan":
        muat_tabel_gui()
        messagebox.showinfo(
            title="Info Mas`e", message="Berhasil dimasukkan ke Kontakku"
        )
    else:
        messagebox.showerror(title="Failed", message=respon)

    muat_tabel_gui()

    input_nama.delete(0, tk.END)
    input_nomor.delete(0, tk.END)


# Button Input Kontak
button_input = ttk.Button(
    frame_kiri, text="Tambahkan ke Kontakku", command=tambah_kontak_gui
)
button_input.grid(row=4, column=0, pady=5, padx=10)


# Function Hapus Kontak
def hapus_kontak_gui():
    item_terpilih = list_kontak.selection()

    if not item_terpilih:
        messagebox.showwarning(
            title="Warning", message="Pilih Kontak yang ingin dihapus"
        )
        return

    target_item = item_terpilih[0]

    respon = Backend.hapus_kontak(target_item)

    if respon == "Kontak Berhasil di hapus":
        muat_tabel_gui()
        messagebox.showinfo(title="Sukses", message=respon)
    else:
        messagebox.showerror(title="Gagal", message=respon)

    muat_tabel_gui()


# Button Hapus Kontak
button_hapus = ttk.Button(
    frame_kiri, text="Hapus dari Kontakku", command=hapus_kontak_gui
)
button_hapus.grid(row=5, column=0, pady=5, padx=10)


# KODE REVISI (BENAR)
def search_kontak_gui():
    kata_kunci = input_cari.get()

    if kata_kunci == "":
        messagebox.showerror(title="Error", message="Harus Masukkan Kontak yang dicari")
        return

    # Backend mengembalikan list of tuple: [(id, nama, nomor)]
    hasil = Backend.search_kontak(kata_kunci)

    for item in list_kontak.get_children():
        list_kontak.delete(item)

    for kontak in hasil:
        # Akses berdasarkan indeks tuple: kontak[1] = Nama, kontak[2] = Nomor
        list_kontak.insert("", tk.END, values=(kontak[1], kontak[2]))


# Button Search
button_cari = ttk.Button(frame_kanan, text="Cari Kontak", command=search_kontak_gui)
button_cari.grid(row=0, column=1, padx=5)


def edit_kontak_gui():
    item_terpilih = list_kontak.selection()

    if not item_terpilih:
        messagebox.showwarning(
            title="Warning", message="Pilih Kontak yang ingin di-edit!"
        )
        return

    # Ambil ID database dari iid baris yang dipilih
    id_kontak = item_terpilih[0]

    nama_baru = input_nama.get()
    nomor_baru = input_nomor.get()

    respon = Backend.edit_kontak_sqlite(id_kontak, nama_baru, nomor_baru)

    if respon == "Kontak Berhasil diubah!":
        messagebox.showinfo(title="Sukses", message=respon)
        muat_tabel_gui()
        input_nama.delete(0, tk.END)
        input_nomor.delete(0, tk.END)
    else:
        messagebox.showerror(title="Gagal", message=respon)


# Button Edit
button_edit = ttk.Button(frame_kiri, text="Edit Kontak", command=edit_kontak_gui)
button_edit.grid(row=6, column=0, pady=5, padx=10)


# Function Reset
def reset_cari_gui():
    input_cari.delete(0, tk.END)
    muat_tabel_gui()


# Button Reset
button_reset = ttk.Button(frame_kanan, text="Refresh", command=reset_cari_gui)
button_reset.grid(row=2, column=2, padx=5)

muat_tabel_gui()
window.mainloop()
