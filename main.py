import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLineEdit, QWidget, QHBoxLayout
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1 = QPushButton('Nguyen')
        self.button2 = QPushButton('Huu')
        self.button3 = QPushButton('Khang')
        self.initUI()
    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        hbox=QHBoxLayout()
        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)
        central_widget.setLayout(hbox)
        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")
        self.setStyleSheet("QPushButton{"
                            "font-size:40px;"
                            "font-family:Arial;"
                            "padding:20px;"
                            "margin:20px;"
                            "border: 3px solid;"
                            "border-radius:20px;"
                            "}"
                           "QPushButton#button1:hover{"
                           "background-color: red"
                           "}"
                           "QPushButton#button2:hover{"
                           "background-color: blue"
                           "}"
                           "QPushButton#button3:hover{"
                           "background-color: green"
                           "}")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
if __name__ == "__main__":
    main()