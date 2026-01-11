# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formDetailTindakan.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QGroupBox,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QTextEdit,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(932, 728)
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(40, 30, 781, 491))
        self.formLayoutWidget = QWidget(self.groupBox)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(80, 40, 631, 131))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.iDDetailLabel = QLabel(self.formLayoutWidget)
        self.iDDetailLabel.setObjectName(u"iDDetailLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.iDDetailLabel)

        self.EditId = QLineEdit(self.formLayoutWidget)
        self.EditId.setObjectName(u"EditId")
        self.EditId.setReadOnly(True)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.EditId)

        self.tindakanLabel = QLabel(self.formLayoutWidget)
        self.tindakanLabel.setObjectName(u"tindakanLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.tindakanLabel)

        self.ComboTindakan = QComboBox(self.formLayoutWidget)
        self.ComboTindakan.setObjectName(u"ComboTindakan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ComboTindakan)

        self.keteranganDetailLabel = QLabel(self.formLayoutWidget)
        self.keteranganDetailLabel.setObjectName(u"keteranganDetailLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.keteranganDetailLabel)

        self.EditKeterangan = QTextEdit(self.formLayoutWidget)
        self.EditKeterangan.setObjectName(u"EditKeterangan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.EditKeterangan)

        self.btnSimpan = QPushButton(self.groupBox)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(120, 180, 91, 31))
        self.btnUbah = QPushButton(self.groupBox)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 180, 101, 31))
        self.btnHapus = QPushButton(self.groupBox)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(450, 180, 91, 31))
        self.tableDetail = QTableWidget(self.groupBox)
        if (self.tableDetail.columnCount() < 4):
            self.tableDetail.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableDetail.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableDetail.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableDetail.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableDetail.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableDetail.setObjectName(u"tableDetail")
        self.tableDetail.setGeometry(QRect(70, 230, 651, 231))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"Detail Tindakan", None))
        self.iDDetailLabel.setText(QCoreApplication.translate("Form", u"ID Detail", None))
        self.tindakanLabel.setText(QCoreApplication.translate("Form", u"Tindakan", None))
        self.keteranganDetailLabel.setText(QCoreApplication.translate("Form", u"Keterangan Detail", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tableDetail.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID Detail", None));
        ___qtablewidgetitem1 = self.tableDetail.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"ID Tindakan", None));
        ___qtablewidgetitem2 = self.tableDetail.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Keterangan", None));
        ___qtablewidgetitem3 = self.tableDetail.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Tanggal Tindakan", None));
    # retranslateUi

