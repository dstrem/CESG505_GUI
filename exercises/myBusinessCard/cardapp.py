from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QHBoxLayout, QVBoxLayout


class CardApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):

        self.resize(700, 700)
        self.move(500, 500)

        self.setWindowTitle('Business Card App')

        #add objects
        vlyt = QVBoxLayout(self)

        hlyt = QHBoxLayout()   #read available size from vertical layout lytv
        vlyt.addLayout(hlyt)

        # LB_name = QLabel("Name:", self)
        # LB_name.move(10, 10)
        LB_name = QLabel("Name:")
        hlyt.addWidget(LB_name)

        # LE_name = QLineEdit("Enter Name", self)
        # LE_name.move(60, 10)
        # LE_name.resize(400, 20)
        LE_name = QLineEdit("Enter your name")
        hlyt.addWidget(LE_name)

        #add second row
        hlyt = QHBoxLayout()
        vlyt.addLayout(hlyt)

        LB_address = QLabel("Address:")
        hlyt.addWidget(LB_address)

        LE_address = QLineEdit("Enter your address")
        hlyt.addWidget(LE_address)

        LB_email = QLabel("Email:")
        hlyt.addWidget(LB_email)

        LE_email = QLineEdit("Enter your email")
        hlyt.addWidget(LE_email)

    def set_defaults(self):
        pass