import sqlite3

DB_NAME = "kontakku.db"

def connect_db():
    conn = sqlite3.connect(DB_NAME)
    return conn

conn = connect_db()
cur = conn.cursor()

# Membuat Table untuk SQLite
cur.execute("""CREATE TABLE IF NOT EXISTS kontak(kontak_id INTEGER PRIMARY KEY, nama_kontak TEXT, nomor_kontak TEXT)""") #Menulis Query SQLite di Python harus pake huruf KAPITAL
conn.commit()
conn.close()

# Tambahkan Kontak
cur.execute("""INSERT INTO kontak(nama_kontak,nomor_kontak)VALUES(?,?)""",(nama_kontak,nomor_kontak))
conn.commit()
conn.close()

# Hapus Kontak
cur.execute("""DELETE FROM kontak WHERE ID = ?""",(kontak_id))
conn.commit()
conn.close()

# Edit Kontak
cur.execute("""UPDATE kontak SET nama_kontak = ?, nomor_kontak = ? WHERE ID = ?""", (nama_kontak_new,nomor_kontak_new,kontak_id))
conn.commit()
conn.close()
