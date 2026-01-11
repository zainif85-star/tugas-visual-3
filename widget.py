import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

from crud_palapa import CrudPalapa

# Import semua form
from divisi import FormDivisi
from pengaduan import FormPengaduan
from tindakan import FormTindakan
from detail_tindakan import FormDetailTindakan


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # Load form.ui
        file = QFile("form.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file, self)
        file.close()

        # Set window
        self.setLayout(self.ui.layout())
        self.resize(900, 600)
        self.setWindowTitle("Aplikasi PaLaPa - Pengaduan Layanan Perguruan Tinggi")

        # CRUD
        self.crud = CrudPalapa()

        # Refresh dashboard saat awal
        self.refresh_dashboard()

        # === HUBUNGKAN MENU ===
        self.ui.actionDivisi.triggered.connect(self.buka_divisi)
        self.ui.actionPengaduan.triggered.connect(self.buka_pengaduan)
        self.ui.actionTindakan.triggered.connect(self.buka_tindakan)
        self.ui.actionDetail_Tindakan.triggered.connect(self.buka_detail_tindakan)
        self.ui.actionExit.triggered.connect(self.keluar_aplikasi)

    # ================= DASHBOARD =================
    def refresh_dashboard(self):
        data = self.crud.get_ringkasan_dashboard()

        self.ui.lblTotalDivisi.setText(
            f"Total Divisi        : {data['total_divisi']}"
        )
        self.ui.lblTotalPengaduan.setText(
            f"Total Pengaduan     : {data['total_pengaduan']}"
        )
        self.ui.lblPengaduanPending.setText(
            f"Pengaduan Pending   : {data['pending']}"
        )
        self.ui.lblPengaduanSelesai.setText(
            f"Pengaduan Selesai   : {data['selesai']}"
        )

    # ================= MENU =================
    def buka_divisi(self):
        self.form_divisi = FormDivisi()
        self.form_divisi.destroyed.connect(self.refresh_dashboard)
        self.form_divisi.show()

    def buka_pengaduan(self):
        self.form_pengaduan = FormPengaduan()
        self.form_pengaduan.destroyed.connect(self.refresh_dashboard)
        self.form_pengaduan.show()

    def buka_tindakan(self):
        self.form_tindakan = FormTindakan()
        self.form_tindakan.show()

    def buka_detail_tindakan(self):
        self.form_detail = FormDetailTindakan()
        self.form_detail.show()

    # ================= EXIT =================
    def keluar_aplikasi(self):
        jawab = QMessageBox.question(
            self,
            "Keluar Aplikasi",
            "Yakin ingin keluar dari aplikasi?",
            QMessageBox.Yes | QMessageBox.No
        )
        if jawab == QMessageBox.Yes:
            QApplication.quit()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
