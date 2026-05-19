from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QLineEdit, QHeaderView, QMessageBox, QLabel, QStackedWidget)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from .components.invert_dialog import MaterialEntryDialog
from .reports_page import ReportsPage
from database.db_manager import DatabaseManager

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inventory Management System")
        self.showMaximized()
        self.db = DatabaseManager()

        # Main Container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- 1. Top Title Bar (Logos + Title) ---
        # Height of the title bar set to match typical navbar proportions (approx 70px)
        title_bar = QWidget()
        title_bar.setFixedHeight(70)
        title_bar.setStyleSheet("background-color: black; border-bottom: 2px solid #343a40;")
        title_layout = QHBoxLayout(title_bar)
        title_layout.setContentsMargins(0, 0, 0, 0) # Remove margins for flush logos

        # Logo 1 with Black Background
        self.logo1 = QLabel()
        self.logo1.setFixedSize(120, 70) # Width can be adjusted, height matches title bar
        self.logo1.setStyleSheet("background-color: black; border-right: 1px solid #444;")
        self.logo1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pix1 = QPixmap("assets/s2r2.png").scaled(100, 55, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.logo1.setPixmap(pix1)
        
        # Title
        app_title = QLabel("Inventory Management")
        app_title.setStyleSheet("font-size: 22px; font-weight: bold; color: white;")
        app_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Logo 2 with Black Background
        self.logo2 = QLabel()
        self.logo2.setFixedSize(120, 70)
        self.logo2.setStyleSheet("background-color: black; border-left: 1px solid #444;")
        self.logo2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pix2 = QPixmap("assets/eagleburgmann.png").scaled(100, 55, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.logo2.setPixmap(pix2)

        title_layout.addWidget(self.logo1)
        title_layout.addStretch()
        title_layout.addWidget(app_title)
        title_layout.addStretch()
        title_layout.addWidget(self.logo2)
        
        main_layout.addWidget(title_bar)

        # --- 2. Navbar (Dashboard | Reports) ---
        navbar = QWidget()
        navbar.setStyleSheet("background-color: black;")
        nav_layout = QHBoxLayout(navbar)
        nav_layout.setContentsMargins(10, 5, 10, 5)

        self.btn_nav_dash = QPushButton("Dashboard")
        self.btn_nav_reports = QPushButton("Reports")
        
        for btn in [self.btn_nav_dash, self.btn_nav_reports]:
            btn.setMinimumHeight(45)
            btn.setFixedWidth(150)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    color: white; 
                    font-weight: bold; 
                    border: none; 
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #333333;
                    border-radius: 5px;
                }
            """)
            nav_layout.addWidget(btn)
        
        nav_layout.addStretch()
        main_layout.addWidget(navbar)

        # --- 3. Stacked Widget (The Pages) ---
        self.stacked_widget = QStackedWidget()
        main_layout.addWidget(self.stacked_widget)

        # Create Pages
        self.setup_dashboard_page()
        self.reports_page = ReportsPage()
        
        self.stacked_widget.addWidget(self.dash_page)
        self.stacked_widget.addWidget(self.reports_page)

        # Navigation Signals
        self.btn_nav_dash.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(0))
        self.btn_nav_reports.clicked.connect(lambda: self.stacked_widget.setCurrentIndex(1))

    def setup_dashboard_page(self):
        self.dash_page = QWidget()
        layout = QVBoxLayout(self.dash_page)

        # Header Search + Invert
        top_layout = QHBoxLayout()
        self.btn_invert = QPushButton("Material Invert")
        self.btn_invert.setFixedWidth(180)
        self.btn_invert.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;")
        
        self.s_order = QLineEdit(); self.s_order.setPlaceholderText("Search Order...")
        self.s_bin = QLineEdit(); self.s_bin.setPlaceholderText("Search Bin...")
        self.s_rack = QLineEdit(); self.s_rack.setPlaceholderText("Search Rack...")

        for w in [self.btn_invert, self.s_order, self.s_bin, self.s_rack]:
            w.setMinimumHeight(50)
            if isinstance(w, QLineEdit): w.textChanged.connect(self.perform_search)
        
        top_layout.addWidget(self.btn_invert)
        top_layout.addWidget(self.s_order); top_layout.addWidget(self.s_bin); top_layout.addWidget(self.s_rack)
        layout.addLayout(top_layout)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Order Number", "Major/Minor Bin", "Rack Number", "Actions"])
        self.table.horizontalHeader().setStyleSheet("font-weight: bold; font-size: 14px; color: white;")
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        # Prevent table-wide editing at the widget level
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers) 
        layout.addWidget(self.table)

        self.btn_invert.clicked.connect(self.handle_invert)
        self.refresh_table()

    def refresh_table(self, data=None):
        if data is None:
            data = self.db.get_available()
        self.table.setRowCount(0)
        for row_idx, (o, b, r) in enumerate(data):
            self.table.insertRow(row_idx)
            for col, val in enumerate([o, b, r]):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                
                # REQ 1: Explicitly disable editing for each item
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                
                self.table.setItem(row_idx, col, item)
                font = item.font()
                font.setBold(True)
                item.setFont(font)

            action_widget = QWidget()
            action_layout = QHBoxLayout(action_widget)
            action_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
            action_layout.setContentsMargins(0,0,0,0)

            btn_edit = QPushButton("Edit")
            btn_dispatch = QPushButton("Material Dispatch")
            btn_edit.setFixedSize(100, 35)
            btn_dispatch.setFixedSize(140, 35)
            btn_edit.setStyleSheet("background-color: #2196F3; color: white; font-weight: bold;")
            btn_dispatch.setStyleSheet("background-color: #f44336; color: white; font-weight: bold;")

            btn_edit.clicked.connect(lambda ch, d=(o, b, r): self.handle_edit(d))
            btn_dispatch.clicked.connect(lambda ch, d=(o, b, r): self.handle_dispatch(d))

            action_layout.addWidget(btn_edit)
            action_layout.addWidget(btn_dispatch)
            self.table.setCellWidget(row_idx, 3, action_widget)

    def perform_search(self):
        results = self.db.filter_materials(self.s_order.text(), self.s_bin.text(), self.s_rack.text())
        self.refresh_table(results)

    def handle_invert(self):
        dialog = MaterialEntryDialog("Add Material", self)
        if dialog.exec():
            self.db.add_material(*dialog.get_data())
            self.refresh_table()

    def handle_edit(self, old_data):
        dialog = MaterialEntryDialog("Edit Material", self, initial_data=old_data)
        if dialog.exec():
            new_data = dialog.get_data()
            self.db.update_material(old_data, new_data)
            self.refresh_table()

    def handle_dispatch(self, data):
        o, b, r = data
        msg = f"Are you sure to dispatch Order: {o}, Bin: {b}, Rack: {r}?"
        reply = QMessageBox.question(self, 'Confirm Dispatch', msg, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            self.db.dispatch_material(o, b, r)
            self.refresh_table()