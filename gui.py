from tkinter import ttk

import customtkinter as ctk

import main as mn
from CTkMessagebox import CTkMessagebox

ctk.set_appearance_mode("Light")
class App(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.geometry("800x500")
        self.title("Kontakku v2")
        self.kelolakontak = mn.KelolaKontak()
        self.frame_form = ctk.CTkFrame(self)
        self.frame_form.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        self.entry_nama = ctk.CTkEntry(self.frame_form)
        self.entry_nama.grid(row=1, column=0, pady=5,padx=10)
        self.entry_nomor = ctk.CTkEntry(self.frame_form)
        self.entry_nomor.grid(row=2, column=0, pady=5, padx=10)
        self.resizable(True,True)
        self.table = ttk.Treeview(self, columns=("ID","Nama","Nomor"), show="headings")
        self.table.grid(row=1, column=1, pady=10, padx=10,sticky='nsew')
        self.grid_columnconfigure(1, weight=1)
        self.table.heading('ID', text='ID')
        self.table.heading('Nama', text='Nama')
        self.table.heading('Nomor', text='Nomor')
        self.table.column('ID', width=200,stretch=True,anchor='center')
        self.table.column('Nama', width=200,stretch=True,anchor='w')
        self.table.column('Nomor', width=200, stretch=True,anchor='center')
        self.table_yscroll = ttk.Scrollbar(master=self,command=self.table.yview, orient='vertical')
        self.table_yscroll.grid(row=1, column=2, sticky="ns")
        self.table_xscroll = ttk.Scrollbar(master=self,command=self.table.xview, orient='horizontal')
        self.table_xscroll.grid(row=2, column=1, sticky="ew")





        self.button_TambahKontak = ctk.CTkButton(self.frame_form,command=self.tambah_kontak, text = "Tambahkan ke Kontak")
        self.button_TambahKontak.grid(row = 4, column =0, pady = 5, padx = 10)
        self.button_Refresh = ctk.CTkButton(self.frame_form,command=self.refresh_kontak, text = "Refresh")
        self.button_Refresh.grid(row=5,column=0, pady= 5, padx = 10)
        self.button_HapusKontak = ctk.CTkButton(self.frame_form, command=self.hapus_kontak, text="Hapus Kontak")
        self.button_HapusKontak.grid(row=6,column=0, pady= 5, padx = 10)
        print("GUI VERSI TERBARU")


    def tambah_kontak(self):
        nama = self.entry_nama.get()
        nomor = self.entry_nomor.get()
        kontak = mn.Kontak(None,nama,nomor)
        self.kelolakontak.tambah_kontak(kontak)

    def tampilkan_kontak(self):
        kontak = self.kelolakontak.display_kontak()
        for kontak_show in kontak:
            self.table.insert('','end',values=(kontak_show))

    def refresh_kontak(self):
        kontak_show = self.kelolakontak.display_kontak()
        for kontak in self.table.get_children():
            self.table.delete(kontak)
        kontak_baru = kontak_show
        for kontak in kontak_baru:
            self.table.insert('','end', iid=kontak[0], values=(kontak[0],kontak[1],kontak[2]))

    def hapus_kontak(self):
        print("METHOD HAPUS DIPANGGIL")
        kontak_terpilih = self.table.selection()

        if not kontak_terpilih:
            CTkMessagebox(title="Warning", message="Pilih Kontak yang ingin dihapus")
            return

        penghapusan = self.kelolakontak.hapus_kontak(kontak_terpilih[0])
        print(repr(penghapusan))
        
        if penghapusan == "Kontak berhasil dihapus":
            self.refresh_kontak()
            CTkMessagebox(title="Sukses", message="Kontak berhasil dihapus")
        else:
            CTkMessagebox(title="Gagal", message="Kontak tidak berhasil dihapus")
            






















app = App()
app.mainloop()
