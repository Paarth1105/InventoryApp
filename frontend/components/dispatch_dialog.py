from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QHBoxLayout

class DispatchDialog(QDialog):
    def __init__(self, material_id, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Confirm Dispatch")
        layout = QVBoxLayout(self)

        layout.addWidget(QLabel(f"Are you sure to dispatch: {material_id}?"))
        
        btn_layout = QHBoxLayout()
        self.dispatch_btn = QPushButton("Dispatch")
        self.cancel_btn = QPushButton("Cancel")
        btn_layout.addWidget(self.dispatch_btn)
        btn_layout.addWidget(self.cancel_btn)

        layout.addLayout(btn_layout)
        self.dispatch_btn.clicked.connect(self.accept)
        self.cancel_btn.clicked.connect(self.reject)