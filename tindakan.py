# tindakan.py
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile, QDate
from PySide6.QtUiTools import QUiLoader
from crud_palapa import CrudPalapa
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QSizePolicy


class FormTindakan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load UI
        file = QFile("formTindakan.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file, self)
        file.close()

        self.crud = CrudPalapa()

        # === KONFIGURASI TAMPILAN TABEL TINDAKAN ===
        table = self.ui.tableTindakan

        # Tabel mengisi area
        table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Kolom terakhir (keterangan) stretch
        table.horizontalHeader().setStretchLastSection(True)

        # Aktifkan word wrap
        table.setWordWrap(True)
        table.resizeRowsToContents()

        # Tinggi baris
        table.verticalHeader().setDefaultSectionSize(60)
        table.verticalHeader().setMinimumSectionSize(40)

        # Lebar kolom
        table.setColumnWidth(0, 100)   # ID
        table.setColumnWidth(1, 130)   # ID Pengaduan
        table.setColumnWidth(2, 120)  # Tanggal
        # Kolom 3 (Keterangan) stretch otomatis

        # Sembunyikan nomor baris
        table.verticalHeader().setVisible(False)

        # Header bold + abu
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

        # Warna sel bergantian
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

        # Isi Combo Pengaduan
        self.isi_combo_pengaduan()

        # Set tanggal hari ini
        self.ui.EditTanggal.setDate(QDate.currentDate())

        # Tampilkan data
        self.refresh_tabel()

        # Klik tabel untuk edit
        self.ui.tableTindakan.itemClicked.connect(self.isi_form_dari_tabel)

    def isi_combo_pengaduan(self):
        data = self.crud.ambil_semua_pengaduan()
        self.ui.ComboPengaduan.clear()

        for item in data:
            text = f"ID {item['IdPengaduan']} - {item['keterangan']}"
            self.ui.ComboPengaduan.addItem(text, item["IdPengaduan"])

    def refresh_tabel(self):
        data = self.crud.ambil_semua_tindakan()
        table = self.ui.tableTindakan
        table.setRowCount(0)

        for row_idx, row_data in enumerate(data):
            table.insertRow(row_idx)

            item_id = QTableWidgetItem(str(row_data["IdTindakan"]))
            item_pengaduan = QTableWidgetItem(str(row_data["pengaduan_id"]))
            tanggal_str = row_data["tanggal"].strftime("%d/%m/%Y") if row_data["tanggal"] else ""
            item_tanggal = QTableWidgetItem(tanggal_str)
            item_ket = QTableWidgetItem(row_data["pengaduan_ket"])

            # === ALIGNMENT KONSISTEN ===
            item_id.setTextAlignment(Qt.AlignCenter)
            item_pengaduan.setTextAlignment(Qt.AlignCenter)
            item_tanggal.setTextAlignment(Qt.AlignCenter)
            item_ket.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)

            table.setItem(row_idx, 0, item_id)
            table.setItem(row_idx, 1, item_pengaduan)
            table.setItem(row_idx, 2, item_tanggal)
            table.setItem(row_idx, 3, item_ket)

            table.resizeRowsToContents()

    def simpan(self):
        pengaduan_id = self.ui.ComboPengaduan.currentData()
        tanggal = self.ui.EditTanggal.date().toString("yyyy-MM-dd")

        if not pengaduan_id:
            QMessageBox.warning(self, "Input Kurang", "Pilih pengaduan terlebih dahulu!")
            return

        self.crud.simpan_tindakan(pengaduan_id, tanggal)
        QMessageBox.information(self, "Sukses", "Tindakan berhasil disimpan!")
        self.bersihkan_form()
        self.refresh_tabel()
        self.isi_combo_pengaduan()  # Refresh kalau ada perubahan

    def ubah(self):
        id_tindakan = self.ui.EditId.text()
        if not id_tindakan:
            QMessageBox.warning(self, "Pilih Data", "Klik data di tabel dulu!")
            return
        pengaduan_id = self.ui.ComboPengaduan.currentData()
        tanggal = self.ui.EditTanggal.date().toString("yyyy-MM-dd")

        self.crud.ubah_tindakan(int(id_tindakan), pengaduan_id, tanggal)
        QMessageBox.information(self, "Sukses", "Tindakan berhasil diubah!")
        self.refresh_tabel()

    def hapus(self):
        id_tindakan = self.ui.EditId.text()
        if not id_tindakan:
            QMessageBox.warning(self, "Pilih Data", "Klik data di tabel dulu!")
            return
        jawab = QMessageBox.question(self, "Konfirmasi", "Yakin hapus tindakan ini?")
        if jawab == QMessageBox.Yes:
            self.crud.hapus_tindakan(int(id_tindakan))
            QMessageBox.information(self, "Sukses", "Tindakan berhasil dihapus!")
            self.bersihkan_form()
            self.refresh_tabel()

    def isi_form_dari_tabel(self, item):
        row = item.row()
        id_tindakan = self.ui.tableTindakan.item(row, 0).text()
        pengaduan_id = self.ui.tableTindakan.item(row, 1).text()
        tanggal_str = self.ui.tableTindakan.item(row, 2).text()

        self.ui.EditId.setText(id_tindakan)
        # Set combo pengaduan berdasarkan ID
        index = self.ui.ComboPengaduan.findData(int(pengaduan_id))
        if index >= 0:
            self.ui.ComboPengaduan.setCurrentIndex(index)
        self.ui.EditTanggal.setDate(QDate.fromString(tanggal_str, "dd/MM/yyyy"))

    def bersihkan_form(self):
        self.ui.EditId.clear()
        self.ui.EditTanggal.setDate(QDate.currentDate())
        self.ui.ComboPengaduan.setCurrentIndex(0)
