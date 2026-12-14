import logging

import database as db

logger = logging.getLogger(__name__)

# Initialisasi Database
db.buat_table()

class Kontak:

    def __init__(self,kontak_id,nama_kontak,nomor_kontak):
        self.kontak_id = kontak_id
        if self.kontak_id is None:
            self.kontak_id = db.generate_id()
        
        self.nama_kontak = nama_kontak
        self.nomor_kontak = nomor_kontak
        

    def lihat_kontak(self):
        print(self.kontak_id)
        print(self.nama_kontak)
        print(self.nomor_kontak)


class KelolaKontak:

    def __init__(self):
        self.kontak_list = []


    def tambah_kontak(self,kontak):
        db.masukkan_kontak(kontak.kontak_id,kontak.nama_kontak,kontak.nomor_kontak)
        self.kontak_list.append(kontak)
        return "Kontak telah ditambahkan"


    def hapus_kontak(self,kontak_id) -> int:
        hasil = db.hapus_kontak(kontak_id)
        if hasil >= 1:
            for kontak in self.kontak_list:
                if kontak_id == kontak.kontak_id:
                    self.kontak_list.remove(kontak)
                    break
        return hasil

    def search_kontak(self,kata_kunci):
        hasil = db.search_kontak(kata_kunci)
        return hasil

    def edit_kontak(self,id_kontak,nama_kontak_baru,nomor_kontak_baru):
        return db.edit_kontak(id_kontak,nama_kontak_baru,nomor_kontak_baru)

    def display_kontak(self):
        kontak_display = db.show_kontak()
        for kontak in kontak_display:
            display = Kontak(kontak[0],kontak[1],kontak[2])
            display.lihat_kontak()
        return kontak_display


