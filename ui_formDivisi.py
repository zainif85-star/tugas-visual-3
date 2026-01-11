# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formDivisi.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QGroupBox, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QTextEdit, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(625, 526)
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(40, 20, 531, 441))
        self.formLayoutWidget = QWidget(self.groupBox)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(100, 30, 301, 121))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDDivisiLabel = QLabel(self.formLayoutWidget)
        self.iDDivisiLabel.setObjectName(u"iDDivisiLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDDivisiLabel)

        self.EditId = QLineEdit(self.formLayoutWidget)
        self.EditId.setObjectName(u"EditId")
        self.EditId.setReadOnly(True)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditId)

        self.namaDivisiLabel = QLabel(self.formLayoutWidget)
        self.namaDivisiLabel.setObjectName(u"namaDivisiLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.namaDivisiLabel)

        self.EditNama = QLineEdit(self.formLayoutWidget)
        self.EditNama.setObjectName(u"EditNama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.EditNama)

        self.deskripsiLabel = QLabel(self.formLayoutWidget)
        self.deskripsiLabel.setObjectName(u"deskripsiLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.deskripsiLabel)

        self.EditDeskripsi = QTextEdit(self.formLayoutWidget)
        self.EditDeskripsi.setObjectName(u"EditDeskripsi")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditDeskripsi)

        self.btnSimpan = QPushButton(self.groupBox)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(150, 160, 56, 18))
        self.btnUbah = QPushButton(self.groupBox)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(230, 160, 56, 18))
        self.btnHapus = QPushButton(self.groupBox)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(310, 160, 56, 18))
        self.tableDivisi = QTableWidget(self.groupBox)
        if (self.tableDivisi.columnCount() < 3):
            self.tableDivisi.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableDivisi.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableDivisi.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableDivisi.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableDivisi.setObjectName(u"tableDivisi")
        self.tableDivisi.setGeometry(QRect(80, 190, 421, 231))
        self.tableDivisi.horizontalHeader().setStretchLastSection(True)

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"Data Divisi", None))
        self.iDDivisiLabel.setText(QCoreApplication.translate("Form", u"ID Divisi", None))
        self.namaDivisiLabel.setText(QCoreApplication.translate("Form", u"Nama Divisi", None))
        self.deskripsiLabel.setText(QCoreApplication.translate("Form", u"Deskripsi", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tableDivisi.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID", None));
        ___qtablewidgetitem1 = self.tableDivisi.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama", None));
        ___qtablewidgetitem2 = self.tableDivisi.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Deskripsi", None));
    # retranslateUi

