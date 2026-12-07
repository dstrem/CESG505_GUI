from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser


class CardApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):

        self.resize(500, 200)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        #add objects
        lyt = QGridLayout(self)

        #first row
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit("Enter your name")
        lyt.addWidget(self.LE_name, 0, 1)

        #add second row
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit("Enter your address")
        lyt.addWidget(self.LE_address, 1, 1)

        #add remaining code
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit("Enter your city")
        lyt.addWidget(self.LE_city, 2, 1)

        LB_zip = QLabel("ZIP:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit("Enter your ZIP")
        lyt.addWidget(self.LE_zip, 3, 1)

        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit("Enter your phone")
        lyt.addWidget(self.LE_phone, 4, 1)

        #add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 6, 1)

        #add print button
        pushprint = QPushButton("Print")
        lyt.addWidget(pushprint, 5, 0, 1, 2)

        pushprint.clicked.connect(self.on_print_clicked)
        self.LE_name.textEdited.connect(self.on_print_clicked)
        self.LE_address.textEdited.connect(self.on_print_clicked)
        self.LE_city.textEdited.connect(self.on_print_clicked)
        self.LE_zip.textEdited.connect(self.on_print_clicked)
        self.LE_phone.returnPressed.connect(self.on_print_clicked)

    def set_defaults(self):
        pass

    def on_print_clicked(self):
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        card = f"""
        Name: {name}
        Address: {address}
        City: {city}, {zip}
        Phone: {phone}
        """
        # print(card)
        self.viewer.setText(card)