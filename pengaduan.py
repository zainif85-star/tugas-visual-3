# pengaduan.py
from PySide6.QtWidgets import QSizePolicy
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile, QDate
from PySide6.QtUiTools import QUiLoader
from crud_palapa import CrudPalapa
from PySide6.QtCore import Qt


class FormPengaduan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load UI
        file = QFile("formPengaduan.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file, self)
        file.close()

        self.crud = CrudPalapa()

        # === KONFIGURASI TAMPILAN TABEL PENGADUAN ===
        table = self.ui.tablePengaduan

        # Tabel mengisi area
        table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Kolom terakhir (keterangan) stretch
        table.horizontalHeader().setStretchLastSection(True)

        # Aktifkan word wrap (keterangan panjang)
        table.setWordWrap(True)
        table.resizeRowsToContents()

        # Tinggi baris
        table.verticalHeader().setDefaultSectionSize(60)
        table.verticalHeader().setMinimumSectionSize(40)

        # Lebar kolom
        table.setColumnWidth(0, 40)    # ID
        table.setColumnWidth(1, 120)   # Divisi
        table.setColumnWidth(2, 100)   # Tanggal
        table.setColumnWidth(4, 90)    # Status

        # Sembunyikan nomor baris
        table.verticalHeader().setVisible(False)

        # Header bold + background abu
        header = table.horizontalHeader()
        font = header.font()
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

        # Isi ComboBox divisi & status
        self.isi_combo_divisi()
        self.isi_combo_status()

        # Set tanggal hari ini
        self.ui.EditTanggal.setDate(QDate.currentDate())

        # Tampilkan data
        self.refresh_tabel()

        # Klik tabel untuk edit
        self.ui.tablePengaduan.itemClicked.connect(self.isi_form_dari_tabel)

    def isi_combo_divisi(self):
        data = self.crud.ambil_semua_divisi()
        self.ui.ComboDivisi.clear()
        for item in data:
            self.ui.ComboDivisi.addItem(item["nama"], item["IdDivisi"])  # Text: nama, Data: ID

    def isi_combo_status(self):
        self.ui.ComboStatus.clear()
        self.ui.ComboStatus.addItems(["Pending", "Diproses", "Selesai"])

    def refresh_tabel(self):
        data = self.crud.ambil_semua_pengaduan()
        table = self.ui.tablePengaduan
        table.setRowCount(0)

        for row_idx, row_data in enumerate(data):
            table.insertRow(row_idx)

            item_id = QTableWidgetItem(str(row_data["IdPengaduan"]))
            item_divisi = QTableWidgetItem(row_data["divisi_nama"])
            item_tanggal = QTableWidgetItem(row_data["tanggal"].strftime("%d/%m/%Y"))
            item_ket = QTableWidgetItem(row_data["keterangan"])
            item_status = QTableWidgetItem(row_data["status"])

            # === ALIGNMENT (SAMAKAN DENGAN DIVISI) ===
            item_id.setTextAlignment(Qt.AlignCenter)
            item_divisi.setTextAlignment(Qt.AlignCenter)
            item_tanggal.setTextAlignment(Qt.AlignCenter)
            item_status.setTextAlignment(Qt.AlignCenter)
            item_ket.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)

            table.setItem(row_idx, 0, item_id)
            table.setItem(row_idx, 1, item_divisi)
            table.setItem(row_idx, 2, item_tanggal)
            table.setItem(row_idx, 3, item_ket)
            table.setItem(row_idx, 4, item_status)

            table.resizeRowsToContents()

    def simpan(self):
        divisi_id = self.ui.ComboDivisi.currentData()
        tanggal = self.ui.EditTanggal.date().toString("yyyy-MM-dd")
        keterangan = self.ui.EditKeterangan.toPlainText().strip()
        status = self.ui.ComboStatus.currentText()

        if not divisi_id or not keterangan:
            QMessageBox.warning(self, "Input Kurang", "Divisi dan keterangan wajib diisi!")
            return

        self.crud.simpan_pengaduan(divisi_id, tanggal, keterangan, status)
        QMessageBox.information(self, "Sukses", "Pengaduan berhasil disimpan!")
        self.bersihkan_form()
        self.refresh_tabel()
        self.isi_combo_divisi()  # Refresh kalau ada divisi baru

    def ubah(self):
        id_pengaduan = self.ui.EditId.text()
        if not id_pengaduan:
            QMessageBox.warning(self, "Pilih Data", "Klik data di tabel dulu!")
            return
        divisi_id = self.ui.ComboDivisi.currentData()
        tanggal = self.ui.EditTanggal.date().toString("yyyy-MM-dd")
        keterangan = self.ui.EditKeterangan.toPlainText().strip()
        status = self.ui.ComboStatus.currentText()

        self.crud.ubah_pengaduan(int(id_pengaduan), divisi_id, tanggal, keterangan, status)
        QMessageBox.information(self, "Sukses", "Pengaduan berhasil diubah!")
        self.refresh_tabel()

    def hapus(self):
        id_pengaduan = self.ui.EditId.text()
        if not id_pengaduan:
            QMessageBox.warning(self, "Pilih Data", "Klik data di tabel dulu!")
            return
        jawab = QMessageBox.question(self, "Konfirmasi", "Yakin hapus pengaduan ini?")
        if jawab == QMessageBox.Yes:
            self.crud.hapus_pengaduan(int(id_pengaduan))
            QMessageBox.information(self, "Sukses", "Pengaduan berhasil dihapus!")
            self.bersihkan_form()
            self.refresh_tabel()

    def isi_form_dari_tabel(self, item):
        row = item.row()
        id_pengaduan = self.ui.tablePengaduan.item(row, 0).text()
        divisi_nama = self.ui.tablePengaduan.item(row, 1).text()
        tanggal = self.ui.tablePengaduan.item(row, 2).text()
        keterangan = self.ui.tablePengaduan.item(row, 3).text()
        status = self.ui.tablePengaduan.item(row, 4).text()

        self.ui.EditId.setText(id_pengaduan)
        # Set combo divisi berdasarkan nama
        index = self.ui.ComboDivisi.findText(divisi_nama)
        if index >= 0:
            self.ui.ComboDivisi.setCurrentIndex(index)
        self.ui.EditTanggal.setDate(QDate.fromString(tanggal, "yyyy-MM-dd"))
        self.ui.EditKeterangan.setPlainText(keterangan)
        self.ui.ComboStatus.setCurrentText(status)

    def bersihkan_form(self):
        self.ui.EditId.clear()
        self.ui.EditKeterangan.clear()
        self.ui.EditTanggal.setDate(QDate.currentDate())
        self.ui.ComboStatus.setCurrentIndex(0)
