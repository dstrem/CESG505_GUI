from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser, QComboBox, QMessageBox


class CardApp(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):

        self.resize(500, 500)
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

        #add remaining rows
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

        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit("Enter your email")
        lyt.addWidget(self.LE_email, 5, 1)

        # Date of birth(DOB).Do this by using three instances of QComboBox, one each for year, month, and day.
        LB_Month = QLabel("DOB(Month):")
        lyt.addWidget(LB_Month, 6, 0)

        self.LE_Month = QComboBox()
        self.LE_Month.addItems(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sept", "Oct", "Nov", "Dec"])
        lyt.addWidget(self.LE_Month, 6, 1)

        LB_Day = QLabel("DOB(Day):")
        lyt.addWidget(LB_Day, 7, 0)

        self.LE_Day = QComboBox()
        for i in range(1,32,1):
            day = self.LE_Day.addItem(str(i))
        self.LE_Day.addItems([day])
        lyt.addWidget(self.LE_Day, 7, 1)

        LB_Year = QLabel("DOB(Year):")
        lyt.addWidget(LB_Year, 8, 0)

        self.LE_Year = QComboBox()
        for i in range(1900,2027,1):
            year = self.LE_Year.addItem(str(i))
        self.LE_Year.addItems([year])
        lyt.addWidget(self.LE_Year, 8, 1)

        #add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 10, 1)

        self.LE_name.textEdited.connect(self.on_edits)
        self.LE_address.textEdited.connect(self.on_edits)
        self.LE_city.textEdited.connect(self.on_edits)
        self.LE_zip.textEdited.connect(self.on_edits)
        self.LE_phone.textEdited.connect(self.on_edits)
        self.LE_email.textEdited.connect(self.on_edits)
        self.LE_Month.activated.connect(self.on_edits)
        self.LE_Day.activated.connect(self.on_edits)
        self.LE_Year.activated.connect(self.on_edits)

        #add print button
        # Change the Print button behavior to pop up a QMessageBox with the business card information on it.
        # That box should have just one OK button to close it.
        pushprint = QPushButton("Print")
        lyt.addWidget(pushprint, 9, 0, 1, 2)

        pushprint.clicked.connect(self.on_print_clicked)

    def on_print_clicked(self):
        msgBox = QMessageBox(self)
        msgBox.setText(self.viewer.toPlainText())
        msgBox.exec()

    def set_defaults(self):
        pass

    def on_edits(self):
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()
        month =  self.LE_Month.currentText()
        day = self.LE_Day.currentText()
        year = self.LE_Year.currentText()
        card = f"""
        Name: {name}
        Address: {address}
        City: {city}, {zip}
        Phone: {phone}
        Email: {email}
        DOB: {month} {day}, {year}
        """
        # print(card)
        self.viewer.setText(card)