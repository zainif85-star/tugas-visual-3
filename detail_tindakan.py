# detail_tindakan.py
from PySide6.QtWidgets import QWidget, QTableWidgetItem, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_palapa import CrudPalapa
from PySide6.QtWidgets import QSizePolicy
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt


class FormDetailTindakan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Load UI
        file = QFile("formDetailTindakan.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file, self)
        file.close()

        self.crud = CrudPalapa()

        # ================= TAMPILAN FORM =================
        self.resize(900, 600)
        self.setWindowTitle("Manajemen Detail Tindakan")

        # TextEdit keterangan lebih nyaman
        self.ui.EditKeterangan.setMinimumHeight(120)

        # Tombol seragam
        self.ui.btnSimpan.setMinimumWidth(80)
        self.ui.btnUbah.setMinimumWidth(80)
        self.ui.btnHapus.setMinimumWidth(80)

        # ================= KONFIGURASI TABEL =================
        table = self.ui.tableDetail

        table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        table.horizontalHeader().setStretchLastSection(True)

        # Wrap teks & auto tinggi baris
        table.setWordWrap(True)
        table.resizeRowsToContents()
        table.verticalHeader().setDefaultSectionSize(60)
        table.verticalHeader().setMinimumSectionSize(40)
        table.verticalHeader().setVisible(False)

        # Lebar kolom
        table.setColumnWidth(0, 100)   # ID Detail
        table.setColumnWidth(1, 110)   # ID Tindakan
        table.setColumnWidth(2, 200)  # Keterangan
        # Kolom 3 (Tanggal) stretch

        # Header bold & abu-abu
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

        # Warna baris selang-seling
        table.setAlternatingRowColors(True)
        table.setStyleSheet("""
            QTableWidget {
                alternate-background-color: #f8f8f8;
                background-color: white;
                gridline-color: #d0d0d0;
            }
        """)

        # ================= COMBOBOX =================
        self.ui.ComboTindakan.setSizeAdjustPolicy(
            self.ui.ComboTindakan.SizeAdjustPolicy.AdjustToContents
        )


        # Connect tombol
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)

        # Isi Combo Tindakan
        self.isi_combo_tindakan()

        # Tampilkan data
        self.refresh_tabel()

        # Klik tabel untuk edit
        self.ui.tableDetail.itemClicked.connect(self.isi_form_dari_tabel)

    def isi_combo_tindakan(self):
        data = self.crud.ambil_semua_tindakan()
        self.ui.ComboTindakan.clear()

        for item in data:
            text = (
            f"ID {item['IdTindakan']} | "
            f"{item['tanggal'].strftime('%d/%m/%Y')} | "
            f"{item['pengaduan_ket']}"
            )
            self.ui.ComboTindakan.addItem(text, item["IdTindakan"])

            # Tooltip full teks
            self.ui.ComboTindakan.setItemData(
            self.ui.ComboTindakan.count() - 1,
            item["pengaduan_ket"],
            Qt.ToolTipRole
            )

    def refresh_tabel(self):
        data = self.crud.ambil_semua_detail_tindakan()
        table = self.ui.tableDetail

        table.setRowCount(0)

        for row_idx, row_data in enumerate(data):
            table.insertRow(row_idx)

            # ID Detail
            item_id = QTableWidgetItem(str(row_data["IdDetail"]))
            item_id.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, 0, item_id)

            # ID Tindakan
            item_tindakan = QTableWidgetItem(str(row_data["tindakan_id"]))
            item_tindakan.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, 1, item_tindakan)

            # Keterangan (wrap otomatis)
            item_ket = QTableWidgetItem(row_data["keterangan"])
            item_ket.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            table.setItem(row_idx, 2, item_ket)

            # Tanggal
            tanggal_str = (
            row_data["tindakan_tgl"].strftime("%d/%m/%Y")
            if row_data["tindakan_tgl"] else ""
            )
            item_tgl = QTableWidgetItem(tanggal_str)
            item_tgl.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, 3, item_tgl)

            # Pastikan tinggi baris menyesuaikan isi teks
            table.resizeRowsToContents()

    def simpan(self):
        tindakan_id = self.ui.ComboTindakan.currentData()
        keterangan = self.ui.EditKeterangan.toPlainText().strip()

        if not tindakan_id or not keterangan:
            QMessageBox.warning(self, "Input Kurang", "Pilih tindakan dan isi keterangan!")
            return

        self.crud.simpan_detail_tindakan(tindakan_id, keterangan)
        QMessageBox.information(self, "Sukses", "Detail tindakan berhasil disimpan!")
        self.bersihkan_form()
        self.refresh_tabel()
        self.isi_combo_tindakan()

    def ubah(self):
        id_detail = self.ui.EditId.text()
        if not id_detail:
            QMessageBox.warning(self, "Pilih Data", "Klik data di tabel dulu!")
            return
        tindakan_id = self.ui.ComboTindakan.currentData()
        keterangan = self.ui.EditKeterangan.toPlainText().strip()

        self.crud.ubah_detail_tindakan(int(id_detail), tindakan_id, keterangan)
        QMessageBox.information(self, "Sukses", "Detail tindakan berhasil diubah!")
        self.refresh_tabel()

    def hapus(self):
        id_detail = self.ui.EditId.text()
        if not id_detail:
            QMessageBox.warning(self, "Pilih Data", "Klik data di tabel dulu!")
            return
        jawab = QMessageBox.question(self, "Konfirmasi", "Yakin hapus detail tindakan ini?")
        if jawab == QMessageBox.Yes:
            self.crud.hapus_detail_tindakan(int(id_detail))
            QMessageBox.information(self, "Sukses", "Detail tindakan berhasil dihapus!")
            self.bersihkan_form()
            self.refresh_tabel()

    def isi_form_dari_tabel(self, item):
        row = item.row()
        id_detail = self.ui.tableDetail.item(row, 0).text()
        tindakan_id = self.ui.tableDetail.item(row, 1).text()
        keterangan = self.ui.tableDetail.item(row, 2).text()

        self.ui.EditId.setText(id_detail)
        index = self.ui.ComboTindakan.findData(int(tindakan_id))
        if index >= 0:
            self.ui.ComboTindakan.setCurrentIndex(index)
        self.ui.EditKeterangan.setPlainText(keterangan)

    def bersihkan_form(self):
        self.ui.EditId.clear()
        self.ui.EditKeterangan.clear()
        self.ui.ComboTindakan.setCurrentIndex(0)
