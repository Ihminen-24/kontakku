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


    def hapus_kontak(self,kontak):
        hasil = db.hapus_kontak(kontak.kontak_id)
        if hasil >= 1:
            try:
                self.kontak_list.remove(kontak)
            except ValueError:
                logger.warning("kontak_id di list tidak ditemukan")
            return "Kontak berhasil dihapus"
        elif hasil == 0:
            return "ID tidak ditemukan"

    def search_kontak(self,kontak_id):
        result = db.search_kontak(kontak_id)
        if result is not None:
            return result

    def edit_kontak(self,kontak,nama_kontak_new,nomor_kontak_new):
        kontak_baru = db.edit_kontak(kontak.kontak_id,nama_kontak_new,nomor_kontak_new)
        if kontak_baru == 1:
            kontak.nama_kontak = nama_kontak_new
            kontak.nomor_kontak = nomor_kontak_new
            return "Kontak Berhasil diganti"
        elif kontak_baru == 0:
            return "Kontak gagal diganti"

    def display_kontak(self):
        kontak_display = db.show_kontak()
        for kontak in kontak_display:
            kontak.lihat_kontak(kontak[1])


jasmine = Kontak("Jasmine","085666554")
samsudin = Kontak("samsudin","08566757574")
kontak = KelolaKontak()

kontak.tambah_kontak(jasmine)
kontak.display_kontak()
kontak.tambah_kontak(samsudin)
kontak.edit_kontak(jasmine,"Jasmin","0854343433322")
#print(kontak.hapus_kontak(samsudin))
#kontak.kontak_list(kontak_id)
#print(kontak.hapus_kontak(jasmine))
kontak.display_kontak()
#kontak.kontak_list()
