
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from UI import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton_7.clicked.connect(self.write)
        self.ui.pushButton_8.clicked.connect(self.write)
        self.ui.pushButton_9.clicked.connect(self.write)
        self.ui.pushButton_10.clicked.connect(self.write)
        self.ui.pushButton_11.clicked.connect(self.write)
        self.ui.pushButton_12.clicked.connect(self.write)
        self.ui.pushButton_13.clicked.connect(self.write)
        self.ui.pushButton_14.clicked.connect(self.write)
        self.ui.pushButton_15.clicked.connect(self.write)
        self.ui.pushButton_16.clicked.connect(self.write)
        self.ui.pushButton_17.clicked.connect(self.write)
        self.ui.pushButton_18.clicked.connect(self.write)
        self.ui.pushButton_19.clicked.connect(self.write)
        self.ui.pushButton_20.clicked.connect(self.write)
        self.ui.pushButton_21.clicked.connect(self.write)
        self.ui.pushButton_22.clicked.connect(self.write)

    def write(self):
        btn = self.sender()
        btn_text = btn.text()
        label_text = self.ui.label.text()
        self.ui.label.setText(label_text+btn_text)

app = QApplication(sys.argv)     
window = MainWindow()
window.show()
sys.exit(app.exec_())
