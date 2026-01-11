# crud_palapa.py
import mysql.connector
from PySide6.QtWidgets import QMessageBox

class CrudPalapa:
    def __init__(self):
        try:
            self.koneksi = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="db_palapa"
            )

            if self.koneksi.is_connected():
                print("Koneksi ke db_palapa berhasil!")

        except mysql.connector.Error as err:
            QMessageBox.critical(
                None,
                "Error Koneksi",
                f"Gagal koneksi database:\n{err}"
            )
            self.koneksi = None

    # ==================== DIVISI ====================
    def simpan_divisi(self, nama, deskripsi):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "INSERT INTO divisi (nama, deskripsi) VALUES (%s, %s)"
        val = (nama, deskripsi)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ubah_divisi(self, id_divisi, nama, deskripsi):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "UPDATE divisi SET nama = %s, deskripsi = %s WHERE IdDivisi = %s"
        val = (nama, deskripsi, id_divisi)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def hapus_divisi(self, id_divisi):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "DELETE FROM divisi WHERE IdDivisi = %s"
        val = (id_divisi,)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ambil_semua_divisi(self):
        if not self.koneksi: return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("SELECT * FROM divisi ORDER BY IdDivisi")
        data = cursor.fetchall()
        cursor.close()
        return data

    # Nanti kita tambah fungsi untuk pengaduan, tindakan, detail_tindakan

    # ==================== PENGADUAN ====================
    def simpan_pengaduan(self, divisi_id, tanggal, keterangan, status):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "INSERT INTO pengaduan (divisi_id, tanggal, keterangan, status) VALUES (%s, %s, %s, %s)"
        val = (divisi_id, tanggal, keterangan, status)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ubah_pengaduan(self, id_pengaduan, divisi_id, tanggal, keterangan, status):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "UPDATE pengaduan SET divisi_id=%s, tanggal=%s, keterangan=%s, status=%s WHERE IdPengaduan=%s"
        val = (divisi_id, tanggal, keterangan, status, id_pengaduan)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def hapus_pengaduan(self, id_pengaduan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "DELETE FROM pengaduan WHERE IdPengaduan=%s"
        val = (id_pengaduan,)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ambil_semua_pengaduan(self):
        if not self.koneksi: return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.IdPengaduan, p.tanggal, p.keterangan, p.status, d.nama AS divisi_nama
            FROM pengaduan p
            JOIN divisi d ON p.divisi_id = d.IdDivisi
            ORDER BY p.IdPengaduan DESC
        """)
        data = cursor.fetchall()
        cursor.close()
        return data

    # ==================== TINDAKAN ====================
    def simpan_tindakan(self, pengaduan_id, tanggal):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "INSERT INTO tindakan (pengaduan_id, tanggal) VALUES (%s, %s)"
        val = (pengaduan_id, tanggal)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ubah_tindakan(self, id_tindakan, pengaduan_id, tanggal):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "UPDATE tindakan SET pengaduan_id=%s, tanggal=%s WHERE IdTindakan=%s"
        val = (pengaduan_id, tanggal, id_tindakan)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def hapus_tindakan(self, id_tindakan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "DELETE FROM tindakan WHERE IdTindakan=%s"
        val = (id_tindakan,)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ambil_semua_tindakan(self):
        if not self.koneksi: return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("""
        SELECT
        t.IdTindakan,
        t.tanggal,
        t.pengaduan_id,                  -- Tambahkan ini eksplisit
        p.keterangan AS pengaduan_ket,
        p.IdPengaduan
        FROM tindakan t
        JOIN pengaduan p ON t.pengaduan_id = p.IdPengaduan
        ORDER BY t.IdTindakan DESC
        """)
        data = cursor.fetchall()
        cursor.close()
        return data

    # ==================== DETAIL TINDAKAN ====================
    def simpan_detail_tindakan(self, tindakan_id, keterangan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "INSERT INTO detail_tindakan (tindakan_id, keterangan) VALUES (%s, %s)"
        val = (tindakan_id, keterangan)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ubah_detail_tindakan(self, id_detail, tindakan_id, keterangan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "UPDATE detail_tindakan SET tindakan_id=%s, keterangan=%s WHERE IdDetail=%s"
        val = (tindakan_id, keterangan, id_detail)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def hapus_detail_tindakan(self, id_detail):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "DELETE FROM detail_tindakan WHERE IdDetail=%s"
        val = (id_detail,)
        cursor.execute(sql, val)
        self.koneksi.commit()
        cursor.close()

    def ambil_semua_detail_tindakan(self):
        if not self.koneksi: return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("""
        SELECT
        dt.IdDetail,
        dt.keterangan,
        dt.tindakan_id,                  -- Tambahkan ini eksplisit
        t.tanggal AS tindakan_tgl,
        t.IdTindakan
        FROM detail_tindakan dt
        JOIN tindakan t ON dt.tindakan_id = t.IdTindakan
        ORDER BY dt.IdDetail DESC
        """)
        data = cursor.fetchall()
        cursor.close()
        return data

    def get_ringkasan_dashboard(self):
        if not self.koneksi:
            return {
                "total_divisi": 0,
                "total_pengaduan": 0,
                "pending": 0,
                "selesai": 0
            }

        cursor = self.koneksi.cursor(dictionary=True)

        cursor.execute("SELECT COUNT(*) AS total FROM divisi")
        total_divisi = cursor.fetchone()["total"]

        cursor.execute("SELECT COUNT(*) AS total FROM pengaduan")
        total_pengaduan = cursor.fetchone()["total"]

        cursor.execute("SELECT COUNT(*) AS total FROM pengaduan WHERE status = 'Pending'")
        pending = cursor.fetchone()["total"]

        cursor.execute("SELECT COUNT(*) AS total FROM pengaduan WHERE status = 'Selesai'")
        selesai = cursor.fetchone()["total"]

        cursor.close()

        return {
            "total_divisi": total_divisi,
            "total_pengaduan": total_pengaduan,
            "pending": pending,
            "selesai": selesai
        }
