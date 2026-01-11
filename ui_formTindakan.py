# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formTindakan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFormLayout,
    QGroupBox, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(755, 469)
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(50, 20, 641, 431))
        self.formLayoutWidget = QWidget(self.groupBox)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(30, 30, 581, 81))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDTindakanLabel = QLabel(self.formLayoutWidget)
        self.iDTindakanLabel.setObjectName(u"iDTindakanLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDTindakanLabel)

        self.EditId = QLineEdit(self.formLayoutWidget)
        self.EditId.setObjectName(u"EditId")
        self.EditId.setReadOnly(True)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditId)

        self.pengaduanLabel = QLabel(self.formLayoutWidget)
        self.pengaduanLabel.setObjectName(u"pengaduanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.pengaduanLabel)

        self.ComboPengaduan = QComboBox(self.formLayoutWidget)
        self.ComboPengaduan.setObjectName(u"ComboPengaduan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ComboPengaduan)

        self.tanggalTindakanLabel = QLabel(self.formLayoutWidget)
        self.tanggalTindakanLabel.setObjectName(u"tanggalTindakanLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.tanggalTindakanLabel)

        self.EditTanggal = QDateEdit(self.formLayoutWidget)
        self.EditTanggal.setObjectName(u"EditTanggal")
        self.EditTanggal.setCalendarPopup(True)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditTanggal)

        self.btnSimpan = QPushButton(self.groupBox)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(70, 120, 81, 41))
        self.btnUbah = QPushButton(self.groupBox)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(190, 120, 81, 41))
        self.btnHapus = QPushButton(self.groupBox)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(320, 120, 81, 41))
        self.tableTindakan = QTableWidget(self.groupBox)
        if (self.tableTindakan.columnCount() < 4):
            self.tableTindakan.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableTindakan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableTindakan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableTindakan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableTindakan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableTindakan.setObjectName(u"tableTindakan")
        self.tableTindakan.setGeometry(QRect(30, 180, 581, 221))
        self.tableTindakan.horizontalHeader().setStretchLastSection(False)

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"Input Tindakan", None))
        self.iDTindakanLabel.setText(QCoreApplication.translate("Form", u"ID Tindakan", None))
        self.pengaduanLabel.setText(QCoreApplication.translate("Form", u"Pengaduan", None))
        self.tanggalTindakanLabel.setText(QCoreApplication.translate("Form", u"Tanggal Tindakan", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tableTindakan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Tindakan", None));
        ___qtablewidgetitem1 = self.tableTindakan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"ID Pengaduan", None));
        ___qtablewidgetitem2 = self.tableTindakan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Tanggal", None));
        ___qtablewidgetitem3 = self.tableTindakan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Keteranagn Pengaduan", None));
    # retranslateUi

