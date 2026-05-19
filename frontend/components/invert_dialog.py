from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QPushButton, QLabel, QHBoxLayout

class MaterialEntryDialog(QDialog):
    def __init__(self, title="Material Entry", parent=None, initial_data=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumWidth(350)
        layout = QVBoxLayout(self)

        self.order_in = QLineEdit()
        self.order_in.setMaxLength(8)
        self.order_in.setPlaceholderText("8 Characters")

        self.bin_in = QLineEdit()
        self.bin_in.setMaxLength(4)
        self.bin_in.setPlaceholderText("4 Characters")

        self.rack_in = QLineEdit()
        self.rack_in.setMaxLength(2)
        self.rack_in.setPlaceholderText("2 Characters")

        if initial_data: # initial_data is (order, bin, rack)
            self.order_in.setText(initial_data[0])
            self.bin_in.setText(initial_data[1])
            self.rack_in.setText(initial_data[2])

        layout.addWidget(QLabel("Order Number:"))
        layout.addWidget(self.order_in)
        layout.addWidget(QLabel("Major/Minor Bin:"))
        layout.addWidget(self.bin_in)
        layout.addWidget(QLabel("Rack Number:"))
        layout.addWidget(self.rack_in)

        btns = QHBoxLayout()
        self.save_btn = QPushButton("Save")
        self.cancel_btn = QPushButton("Cancel")
        btns.addWidget(self.save_btn)
        btns.addWidget(self.cancel_btn)
        layout.addLayout(btns)

        self.save_btn.clicked.connect(self.accept)
        self.cancel_btn.clicked.connect(self.reject)

    def get_data(self):
        return self.order_in.text(), self.bin_in.text(), self.rack_in.text()