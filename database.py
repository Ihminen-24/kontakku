import sqlite3

DB_NAME = "kontakku.db"

def connect_db():
    conn = sqlite3.connect(DB_NAME)
    return conn



# Membuat Table untuk SQLite
def buat_table():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS kontak(kontak_id TEXT PRIMARY KEY, nama_kontak TEXT, nomor_kontak TEXT)""")
    conn.commit()
    conn.close()

# Tambahkan Kontak
def masukkan_kontak(kontak_id,nama_kontak,nomor_kontak):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""INSERT INTO kontak(kontak_id,nama_kontak,nomor_kontak)VALUES(?,?,?)""", (kontak_id,nama_kontak,nomor_kontak))
    conn.commit()
    conn.close()

def generate_id():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""SELECT kontak_id FROM kontak ORDER BY CAST (SUBSTR(kontak_id,4)as INTEGER) DESC LIMIT 1""")
    result = cur.fetchone()
    conn.close()
    if result is None:
        next_id = 1
    else:
        next_id = result[0][3:]
        next_id = int(next_id)+1
    return f"KN-{next_id:03d}"

# Hapus Kontak
def hapus_kontak(kontak_id)-> int:
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""DELETE FROM kontak WHERE kontak_id = ?""",(kontak_id,))
    hasil = cur.rowcount
    conn.commit()
    conn.close()
    return hasil


# Search Kontak
def search_kontak(kata_kunci):
    conn = connect_db()
    cur = conn.cursor()
    pola = f"%{kata_kunci}%"
    cur.execute("""
        SELECT kontak_id, nama_kontak, nomor_kontak
        FROM kontak
        WHERE kontak_id LIKE ?
        OR nama_kontak LIKE ?
        OR nomor_kontak LIKE ?
    """, (pola, pola, pola))
    result = cur.fetchall()
    conn.close()
    return result

# Edit Kontak
def edit_kontak(kontak_id,nama_kontak_new,nomor_kontak_new):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""UPDATE kontak SET nama_kontak = ?, nomor_kontak = ? WHERE kontak_id = ?""", (nama_kontak_new,nomor_kontak_new,kontak_id))
    kontak_baru = cur.rowcount
    conn.commit()
    conn.close()
    return kontak_baru

def show_kontak():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""SELECT kontak_id, nama_kontak, nomor_kontak FROM kontak ORDER BY CAST(SUBSTR(kontak_id, 4) AS INTEGER) ASC""")
    kontak_display = cur.fetchall()
    conn.close()
    return kontak_display
