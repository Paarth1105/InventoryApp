from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QHeaderView
from PyQt6.QtCore import Qt

class ReportsPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        title = QLabel("Inventory Reports History")
        title.setStyleSheet("font-size: 20px; font-weight: bold; margin: 10px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Demo Table for Reports
        self.report_table = QTableWidget(0, 5)
        self.report_table.setHorizontalHeaderLabels(["Order No", "Bin", "Rack", "Invert Date", "Dispatch Date"])
        self.report_table.horizontalHeader().setStyleSheet("font-weight: bold; font-size: 14px; color: white;")
        self.report_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        layout.addWidget(title)
        layout.addWidget(self.report_table)