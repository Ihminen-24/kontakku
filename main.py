from unittest import result

import database as db



class Kontak:

    def __init__(self,kontak_id,nama_kontak,nomor_kontak):
        self.kontak_id = kontak_id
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
        for kontakID in self.kontak_list:
            if kontak.kontak_id == kontakID.kontak_id:
                return "tidak bisa ditambahkan, ID tidak boleh sama"
        db.masukkan_kontak(kontak.kontak_id,kontak.nama_kontak,kontak.nomor_kontak)
        self.kontak_list.append(kontak)
        return "Kontak telah ditambahkan"


    def hapus_kontak(self,kontak):
        for kontakID in self.kontak_list:
            if kontak.kontak_id == kontakID.kontak_id:
                self.kontak_list.remove(kontakID)
                db.hapus_kontak(kontak.kontak_id)
                return "Kontak berhasil dihapus"
        return "ID tidak ditemukan"
    
    def search_kontak(self,kontak_id):
        result = db.search_kontak(kontak_id)
        if result is not None:
            return result

    def edit_kontak(self,kontak,nama_kontak_new,nomor_kontak_new):
        kontak.nama_kontak = nama_kontak_new
        kontak.nomor_kontak = nomor_kontak_new

    def display_kontak(self):
        for kontak in self.kontak_list:
            kontak.lihat_kontak()


jasmine = Kontak("KN-001","Jasmine","085666554")
samsudin = Kontak("KN-002","samsudin","08566757574")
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