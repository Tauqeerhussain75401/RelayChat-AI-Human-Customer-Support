import sys

from PySide6.QtWidgets import (
    QApplication,
    QFormLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from relaybot.status import BotStatus


class MainWindow(QMainWindow):
    def __init__(self, status: BotStatus):
        super().__init__()
        self.status = status
        self.setWindowTitle("RelayChat Bot")
        self.resize(420, 360)

        root = QWidget()
        layout = QVBoxLayout(root)
        self.form = QFormLayout()
        self.labels: dict[str, QLabel] = {}
        for name, value in status.rows():
            label = QLabel(value)
            self.labels[name] = label
            self.form.addRow(f"{name}:", label)
        layout.addLayout(self.form)

        self.toggle = QPushButton("Turn bot ON")
        self.toggle.clicked.connect(self.on_toggle)
        layout.addWidget(self.toggle)
        self.setCentralWidget(root)

    def on_toggle(self) -> None:
        self.status.bot_on = not self.status.bot_on
        self.toggle.setText("Turn bot OFF" if self.status.bot_on else "Turn bot ON")
        self.refresh()

    def refresh(self) -> None:
        for name, value in self.status.rows():
            self.labels[name].setText(value)


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow(BotStatus())
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
