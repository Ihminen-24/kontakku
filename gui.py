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
        self.entry_nama.grid(row=2, column=0, pady=1,padx=10)
        self.entry_nomor = ctk.CTkEntry(self.frame_form)
        self.entry_nomor.grid(row=4, column=0, pady=1, padx=10)
        self.resizable(True,True)
        self.table = ttk.Treeview(self, columns=("ID","Nama","Nomor"), show="headings")
        self.table.grid(row=1, column=1, pady=10, padx=10, sticky="nsew")
        self.table_yscroll = ttk.Scrollbar(master=self,command=self.table.yview, orient='vertical')
        self.table_yscroll.grid(row=1, column=3, sticky="ns")
        self.table_xscroll = ttk.Scrollbar(master=self,command=self.table.xview, orient='horizontal')
        self.table_xscroll.grid(row=2, column=1, sticky="ew")
        self.table.configure(yscrollcommand=self.table_yscroll.set,xscrollcommand=self.table_xscroll.set)
        self.search = ctk.CTkEntry(self)
        self.search.grid(row=0, column=1, pady=10, padx=10, sticky="ew")
        self.search.bind("<Return>", lambda event: self.search_kontak())
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.table.heading('ID', text='ID')
        self.table.heading('Nama', text='Nama')
        self.table.heading('Nomor', text='Nomor')
        self.table.column('ID', width=200,stretch=True,anchor='center')
        self.table.column('Nama', width=200,stretch=True,anchor='w')
        self.table.column('Nomor', width=200, stretch=True,anchor='center')
        
        


        #Label
        self.entry_nama_label = ctk.CTkLabel(self.frame_form, text="Nama Kontak")
        self.entry_nama_label.grid(row=1, column=0, pady=1, padx=5)

        self.entry_nomor_label = ctk.CTkLabel(self.frame_form, text="Nomor Kontak")
        self.entry_nomor_label.grid(row=3, column=0, pady=1, padx=5)
        

        #Button 
        self.button_TambahKontak = ctk.CTkButton(self.frame_form,command=self.tambah_kontak, text = "Tambahkan ke Kontak")
        self.button_TambahKontak.grid(row = 5, column =0, pady = 5, padx = 10)
        self.button_Refresh = ctk.CTkButton(self.frame_form,command=self.refresh_kontak, text = "Refresh")
        self.button_Refresh.grid(row=6,column=0, pady= 5, padx = 10)
        self.button_HapusKontak = ctk.CTkButton(self.frame_form, command=self.hapus_kontak, text="Hapus Kontak")
        self.button_HapusKontak.grid(row=7,column=0, pady= 5, padx = 10)
        self.button_SimpanKontak = ctk.CTkButton(self.frame_form,command=self.edit_kontak,text="Edit Kontak")
        self.button_SimpanKontak.grid(row=8,column=0, pady= 5, padx = 10)
        self.button_search = ctk.CTkButton(self,command=self.search_kontak,text="Search")
        self.button_search.grid(row=0, column=2, padx=(0, 10), pady=10)

        
    def tambah_kontak(self):
        nama = self.entry_nama.get()
        nomor = self.entry_nomor.get()
        kontak = mn.Kontak(None,nama,nomor)
        self.kelolakontak.tambah_kontak(kontak)
        self.refresh_kontak()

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
        kontak_terpilih = self.table.selection()

        if not kontak_terpilih:
            CTkMessagebox(title="Warning", message="Pilih Kontak yang ingin dihapus")
            return

        penghapusan = self.kelolakontak.hapus_kontak(kontak_terpilih[0])
        
        
        if penghapusan >= 1:
            self.refresh_kontak()
            CTkMessagebox(title="Sukses", message="Kontak berhasil dihapus")
        else:
            CTkMessagebox(title="Gagal", message="Kontak tidak berhasil dihapus")

    def edit_kontak(self):
        kontak_terpilih = self.table.selection()

        if not kontak_terpilih:
            CTkMessagebox(title="Warning", message="Pilih Kontak yang ingin diedit")
            return

        id_kontak = kontak_terpilih[0]

        edit_kontak = self.kelolakontak.search_kontak(id_kontak)

        if edit_kontak:
            popup = ctk.CTkToplevel(self)
            label_nama_baru = ctk.CTkLabel(popup,text='Masukkan nama kontak baru')
            label_nama_baru.grid(row=1, column=0, pady=1, padx=5)
            entry_nama_baru = ctk.CTkEntry(popup)
            entry_nama_baru.grid(row=2, column=0, pady=1,padx=10)
            
            label_nomor_baru = ctk.CTkLabel(popup,text='Masukkan nomor kontak baru')
            label_nomor_baru.grid(row=3, column=0, pady=1, padx=5)
            entry_nomor_baru = ctk.CTkEntry(popup)
            entry_nomor_baru.grid(row=4, column=0, pady=1, padx=5)
            entry_nama_baru.insert(0,edit_kontak[0][1])
            entry_nomor_baru.insert(0,edit_kontak[0][2])
            button_simpan = ctk.CTkButton(popup, command= lambda: self.update_kontak(id_kontak,entry_nama_baru,entry_nomor_baru,popup),text="Simpan")
            button_simpan.grid(row=5, column=0, pady=1, padx=5)
        else:
            CTkMessagebox(title="Error", message="Kontak tidak ditemukan")

    def update_kontak(self,id_kontak,entry_nama_baru,entry_nomor_baru,popup):
        nama_baru = entry_nama_baru.get()
        nomor_baru = entry_nomor_baru.get()
        kontak_baru = self.kelolakontak.edit_kontak(id_kontak,nama_baru,nomor_baru)
        if kontak_baru >= 1:
            self.refresh_kontak()
            popup.destroy()
            CTkMessagebox(title='Sukses', message='Kontak berhasil diubah')
        else:
            CTkMessagebox(title='Gagal', message='Kontak gagal diubah')

    def search_kontak(self):
        kata_kunci = self.search.get()

        if kata_kunci == "":
            CTkMessagebox(title="Error", message="Harus Masukkan kontak yang ingin dicari")
            return

        hasil = self.kelolakontak.search_kontak(kata_kunci)

        for item in self.table.get_children():
            self.table.delete(item)

        if not hasil:
            CTkMessagebox(title="Error", message="Kontak tidak ditemukan")
            return
            
        for kontak in hasil:
            self.table.insert("",index='end', iid=kontak[0] ,values=(kontak[0],kontak[1],kontak[2]))

        

        
            
            
             
        

        

        
        
            






















app = App()
app.mainloop()
