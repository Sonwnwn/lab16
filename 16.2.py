import sys
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QListWidget, QLineEdit, QPushButton, QMessageBox)
class TodoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):

        self.list_widget = QListWidget()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите новую задачу...")
        self.add_button = QPushButton("➕ Добавить")
        self.delete_button = QPushButton("🗑 Удалить")
        self.clear_button = QPushButton("🧹 Очистить")

        main_layout = QVBoxLayout()

        main_layout.addWidget(self.list_widget)

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.input_field)
        input_layout.addWidget(self.add_button)
        input_layout.addWidget(self.delete_button)
        input_layout.addWidget(self.clear_button)

        main_layout.addLayout(input_layout)

        self.setLayout(main_layout)

        self.add_button.clicked.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)

        self.setWindowTitle("📝 Мой Планировщик Задач")
        self.setGeometry(300, 300, 400, 300)

    def add_task(self):
        task = self.input_field.text().strip()
        if task:
            self.list_widget.addItem(task)
            self.input_field.clear()
        else:
            QMessageBox.warning(self, "Ошибка", "Поле задачи не может быть пустым!")

    def delete_task(self):
        current_row = self.list_widget.currentRow()
        if current_row >= 0:
            self.list_widget.takeItem(current_row)
        else:
            QMessageBox.warning(self, "Ошибка", "Пожалуйста, выберите задачу для удаления!")

    def clear_tasks(self):
        if self.list_widget.count() > 0:
            reply = QMessageBox.question(self, 'Подтверждение',
                                         "Вы уверены, что хотите удалить ВСЕ задачи?",
                                         QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                self.list_widget.clear()
        else:
            QMessageBox.information(self, "Информация", "Список задач уже пуст.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TodoApp()
    window.show()
    sys.exit(app.exec())