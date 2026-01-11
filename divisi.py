# divisi.py
from PySide6.QtWidgets import (
    QWidget, QTableWidgetItem, QMessageBox, QSizePolicy
)
from PySide6.QtCore import QFile
from PySide6.QtGui import QFont
from PySide6.QtUiTools import QUiLoader
from crud_palapa import CrudPalapa
from PySide6.QtCore import Qt


class FormDivisi(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load UI dari file .ui
        file = QFile("formDivisi.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file, self)
        file.close()

        # Instance CRUD
        self.crud = CrudPalapa()

        # === PERBAIKAN TAMPILAN VIA KODE ===
        # Ukuran window form lebih besar dan nyaman
        self.resize(900, 600)
        self.setWindowTitle("Manajemen Divisi")

        # Perbesar area deskripsi
        self.ui.EditDeskripsi.setMinimumHeight(120)

        # Tombol lebih lebar dan rapi
        self.ui.btnSimpan.setMinimumWidth(80)
        self.ui.btnUbah.setMinimumWidth(80)
        self.ui.btnHapus.setMinimumWidth(80)

        # Konfigurasi tabel (tableDivisi)
        table = self.ui.tableDivisi

        # Buat tabel mengisi seluruh ruang yang tersedia
        table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Kolom terakhir (Deskripsi) otomatis stretch mengisi sisa lebar window
        table.horizontalHeader().setStretchLastSection(True)

        # === AKTIFKAN WRAP TEKS DI KOLOM DESKRIPSI ===
        # Agar teks panjang pindah baris otomatis
        table.setWordWrap(True)

        # Biar tinggi row otomatis menyesuaikan isi teks (multi-line)
        table.resizeRowsToContents()

        # Optional: Tinggi minimum row biar tidak terlalu kecil
        table.verticalHeader().setDefaultSectionSize(60)  # Tinggi default 60 pixel per row
        table.verticalHeader().setMinimumSectionSize(40)

        # Atur lebar kolom tetap
        table.setColumnWidth(0, 40)   # ID Divisi
        table.setColumnWidth(1, 120)  # Nama Divisi
        # Kolom 2 (Deskripsi) akan stretch otomatis

        # Sembunyikan nomor baris di samping kiri (lebih clean)
        table.verticalHeader().setVisible(False)

        # Header tabel bold dan berlatar abu-abu
        header = table.horizontalHeader()
        font = QFont()
        font.setBold(True)
        header.setFont(font)
        header.setStyleSheet("""
            QHeaderView::section {
                background-color: #d0d0d0;
                padding: 8px;
                border: 1px solid #a0a0a0;
                font-weight: bold;
            }
        """)

        # Baris tabel bergantian warna (lebih mudah dibaca)
        table.setAlternatingRowColors(True)
        table.setStyleSheet("""
            QTableWidget {
                alternate-background-color: #f8f8f8;
                background-color: white;
                gridline-color: #d0d0d0;
            }
        """)

        # Connect tombol
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)

        # Klik item di tabel → isi form otomatis
        self.ui.tableDivisi.itemClicked.connect(self.isi_form_dari_tabel)

        # Tampilkan data saat form dibuka
        self.refresh_tabel()

    def refresh_tabel(self):
        data = self.crud.ambil_semua_divisi()
        table = self.ui.tableDivisi
        table.setRowCount(0)

        for row_idx, row_data in enumerate(data):
                table.insertRow(row_idx)

                item_id = QTableWidgetItem(str(row_data["IdDivisi"]))
                item_nama = QTableWidgetItem(row_data["nama"])
                item_deskripsi = QTableWidgetItem(row_data["deskripsi"] or "")

                # ===== RATA TENGAH =====
                item_id.setTextAlignment(Qt.AlignCenter)
                item_nama.setTextAlignment(Qt.AlignCenter)
                item_deskripsi.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)

                table.setItem(row_idx, 0, item_id)
                table.setItem(row_idx, 1, item_nama)
                table.setItem(row_idx, 2, item_deskripsi)

                table.resizeRowsToContents()

    def simpan(self):
        nama = self.ui.EditNama.text().strip()
        deskripsi = self.ui.EditDeskripsi.toPlainText().strip()

        if not nama:
            QMessageBox.warning(self, "Input Kosong", "Nama divisi harus diisi!")
            return

        self.crud.simpan_divisi(nama, deskripsi)
        QMessageBox.information(self, "Sukses", "Data divisi berhasil disimpan!")

        # Bersihkan form
        self.ui.EditNama.clear()
        self.ui.EditDeskripsi.clear()

        self.refresh_tabel()

    def ubah(self):
        id_divisi = self.ui.EditId.text()
        if not id_divisi:
            QMessageBox.warning(self, "Pilih Data", "Klik salah satu baris di tabel terlebih dahulu!")
            return

        nama = self.ui.EditNama.text().strip()
        deskripsi = self.ui.EditDeskripsi.toPlainText().strip()

        if not nama:
            QMessageBox.warning(self, "Input Kosong", "Nama divisi harus diisi!")
            return

        self.crud.ubah_divisi(int(id_divisi), nama, deskripsi)
        QMessageBox.information(self, "Sukses", "Data divisi berhasil diubah!")
        self.refresh_tabel()

    def hapus(self):
        id_divisi = self.ui.EditId.text()
        if not id_divisi:
            QMessageBox.warning(self, "Pilih Data", "Klik salah satu baris di tabel terlebih dahulu!")
            return

        jawab = QMessageBox.question(self, "Konfirmasi Hapus", "Yakin ingin menghapus divisi ini?")
        if jawab == QMessageBox.Yes:
            self.crud.hapus_divisi(int(id_divisi))
            QMessageBox.information(self, "Sukses", "Data divisi berhasil dihapus!")
            self.ui.EditId.clear()
            self.ui.EditNama.clear()
            self.ui.EditDeskripsi.clear()
            self.refresh_tabel()

    def isi_form_dari_tabel(self, item):
        row = item.row()
        id_divisi = self.ui.tableDivisi.item(row, 0).text()
        nama = self.ui.tableDivisi.item(row, 1).text()
        deskripsi = self.ui.tableDivisi.item(row, 2).text()

        self.ui.EditId.setText(id_divisi)
        self.ui.EditNama.setText(nama)
        self.ui.EditDeskripsi.setPlainText(deskripsi)
