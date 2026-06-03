import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt

class Converter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер валют")
        self.setGeometry(300, 300, 300, 150)

        self.rates = {"USD": 1, "EUR": 0.92, "RUB": 90}

        self.amount = QLineEdit()
        self.amount.setPlaceholderText("Сумма")

        self.from_curr = QComboBox()
        self.from_curr.addItems(self.rates.keys())

        self.to_curr = QComboBox()
        self.to_curr.addItems(self.rates.keys())

        self.btn = QPushButton("Конвертировать")
        self.btn.clicked.connect(self.convert)

        self.result = QLabel("Результат: ")
        self.result.setAlignment(Qt.AlignCenter)  # теперь Qt определён


        layout = QVBoxLayout()
        layout.addWidget(self.amount)
        layout.addWidget(self.from_curr)
        layout.addWidget(self.to_curr)
        layout.addWidget(self.btn)
        layout.addWidget(self.result)
        self.setLayout(layout)

    def convert(self):
        try:
            amount = float(self.amount.text())
            from_c = self.from_curr.currentText()
            to_c = self.to_curr.currentText()
            usd = amount / self.rates[from_c]
            res = usd * self.rates[to_c]
            self.result.setText(f"Результат: {res:.2f} {to_c}")
        except:
            self.result.setText("Ошибка: введите число")

app = QApplication(sys.argv)
w = Converter()
w.show()
sys.exit(app.exec_())