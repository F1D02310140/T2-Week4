"""
Nama    : Syazwani
NIM     : F1D02310140
Kelas   : D

TUGAS 2 WEEK 4 - Kalkulator dengan Event Handling
"""

import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QLabel, QLineEdit, QPushButton,
    QComboBox, QVBoxLayout, QHBoxLayout,
    QMessageBox
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kalkulator")
        self.setGeometry(100, 100, 350, 400)

        self.init_ui()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()

        self.label1 = QLabel("Angka Pertama")
        self.input1 = QLineEdit()
        self.input1.textChanged.connect(self.validate_inputs)
        self.input1.textChanged.connect(self.reset_result)

        self.labelOp = QLabel("Operasi")
        self.combo = QComboBox()
        self.combo.addItems(["+ Tambah", "- Kurang", "× Kali", "÷ Bagi"])

        self.label2 = QLabel("Angka Kedua")
        self.input2 = QLineEdit()
        self.input2.textChanged.connect(self.validate_inputs)
        self.input2.textChanged.connect(self.reset_result)

        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red")

        btn_layout = QHBoxLayout()

        self.btn_hitung = QPushButton("Hitung (Enter)")
        self.btn_hitung.setEnabled(False)
        self.btn_hitung.clicked.connect(self.hitung)

        self.btn_clear = QPushButton("Clear (Esc)")
        self.btn_clear.clicked.connect(self.clear)

        btn_layout.addWidget(self.btn_hitung)
        btn_layout.addWidget(self.btn_clear)

        self.result = QLabel("Hasil: —")
        self.result.setAlignment(Qt.AlignCenter)
        self.result.setStyleSheet("font-size: 16px; padding: 10px;")

        self.status = QLabel("")
        self.status.setStyleSheet("color: red")

        layout.addWidget(self.label1)
        layout.addWidget(self.input1)
        layout.addWidget(self.labelOp)
        layout.addWidget(self.combo)
        layout.addWidget(self.label2)
        layout.addWidget(self.input2)
        layout.addWidget(self.error_label)
        layout.addLayout(btn_layout)
        layout.addWidget(self.result)
        layout.addWidget(self.status)

        central_widget.setLayout(layout)

    def validate_inputs(self):
        valid1 = self.is_number(self.input1.text())
        valid2 = self.is_number(self.input2.text())

        self.set_border(self.input1, valid1)
        self.set_border(self.input2, valid2)

        if not valid2 and self.input2.text() != "":
            self.error_label.setText("⚠ Input harus berupa angka")
        else:
            self.error_label.setText("")

        if valid1 and valid2:
            self.btn_hitung.setEnabled(True)
            self.status.setText("")
        else:
            self.btn_hitung.setEnabled(False)
            self.status.setText("⚠ Input tidak valid — tombol Hitung dinonaktifkan")

    def is_number(self, text):
        try:
            float(text)
            return True
        except:
            return False

    def set_border(self, widget, valid):
        if widget.text() == "":
            widget.setStyleSheet("")
        elif valid:
            widget.setStyleSheet("border: 2px solid green;")
        else:
            widget.setStyleSheet("border: 2px solid red;")

    def reset_result(self):
        self.result.setText("Hasil: —")

    def hitung(self):
        a = float(self.input1.text())
        b = float(self.input2.text())
        op = self.combo.currentIndex()

        try:
            if op == 0:
                hasil = a + b
            elif op == 1:
                hasil = a - b
            elif op == 2:
                hasil = a * b
            elif op == 3:
                if b == 0:
                    raise ZeroDivisionError
                hasil = a / b

            if hasil.is_integer():
                hasil = int(hasil)

            self.result.setText(f"Hasil: {hasil}")

        except ZeroDivisionError:
            self.result.setText("Hasil: Error (bagi nol)")

    def clear(self):
        self.input1.clear()
        self.input2.clear()
        self.result.setText("Hasil: —")
        self.error_label.setText("")
        self.status.setText("")
        self.input1.setStyleSheet("")
        self.input2.setStyleSheet("")
        self.btn_hitung.setEnabled(False)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            if self.btn_hitung.isEnabled():
                self.hitung()
        elif event.key() == Qt.Key_Escape:
            self.clear()

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin keluar?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())