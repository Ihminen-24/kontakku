import sqlite3


# Fungsi Helper untuk Inisialisasi DB & Tabel
def inisialisasi_db():
    conn = sqlite3.connect("Kontakku.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS Kontakku (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Nama TEXT NOT NULL,
            Nomor TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def muat_kontak():
    conn = sqlite3.connect("Kontakku.db")
    cur = conn.cursor()
    cur.execute("SELECT ID, Nama, Nomor FROM Kontakku ORDER BY Nama ASC")
    semua_kontak = cur.fetchall()
    conn.close()
    return semua_kontak


def search_kontak(kata_kunci):
    conn = sqlite3.connect("Kontakku.db")
    cur = conn.cursor()
    keyword_siap = f"%{kata_kunci}%"
    cur.execute(
        "SELECT ID, Nama, Nomor FROM Kontakku WHERE Nama LIKE ?  OR Nomor LIKE ? ORDER BY Nama ASC",
        (keyword_siap,),  # PENTING: koma menandakan tuple
    )
    hasil_pencarian = cur.fetchall()
    conn.close()
    return hasil_pencarian


def tambah_kontak(nama, nomor):
    if not nama.strip() or not nomor.strip():
        return "Gagal: Data tidak boleh kosong!"

    if not nomor.isdigit():
        return "Gagal: Nomor harus berupa angka!"

    conn = sqlite3.connect("Kontakku.db")
    cur = conn.cursor()

    # Cek duplikat nomor sebelum insert
    cur.execute("SELECT ID FROM Kontakku WHERE Nomor = ?", (nomor,))
    if cur.fetchone():
        conn.close()
        return "Gagal: Nomor sudah terdaftar!"

    cur.execute("INSERT INTO Kontakku (Nama, Nomor) VALUES (?, ?)", (nama, nomor))
    conn.commit()
    conn.close()
    return "Kontak Berhasil dimasukkan"


def hapus_kontak(id_kontak):
    conn = sqlite3.connect("Kontakku.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM Kontakku WHERE ID = ?", (id_kontak,))

    if cur.rowcount == 0:
        conn.close()
        return "Gagal: Kontak tidak ditemukan!"

    conn.commit()
    conn.close()
    return "Kontak Berhasil di hapus"


def edit_kontak_sqlite(id_kontak, nama_baru, nomor_baru):
    if not nama_baru.strip() or not nomor_baru.strip():
        return "Gagal: Nama dan Nomor tidak boleh kosong!"

    if not nomor_baru.isdigit():
        return "Gagal: Nomor harus berupa angka!"

    conn = sqlite3.connect("Kontakku.db")
    cur = conn.cursor()

    try:
        # Cek apakah nomor dipakai ID lain
        cur.execute(
            "SELECT ID FROM Kontakku WHERE Nomor = ? AND ID != ?",
            (nomor_baru, id_kontak),
        )
        if cur.fetchone():
            return "Gagal: Nomor sudah dipakai oleh kontak lain!"

        cur.execute(
            "UPDATE Kontakku SET Nama = ?, Nomor = ? WHERE ID = ?",
            (nama_baru, nomor_baru, id_kontak),
        )

        if cur.rowcount == 0:
            return "Gagal: ID Kontak tidak ditemukan!"

        conn.commit()
        return "Kontak Berhasil diubah!"

    except sqlite3.Error as e:
        return f"Database Error: {e}"

    finally:
        conn.close()


# Jalankan pembuat tabel otomatis
inisialisasi_db()
