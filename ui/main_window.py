from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt

class MainWindow(QWidget):
    def __init__(self, username, logout_callback):
        super().__init__()
        self.username = username
        self.logout_callback = logout_callback
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("Main Application")
        self.setGeometry(300, 300, 500, 400)
        
        layout = QVBoxLayout()
        
        welcome_label = QLabel(f"Welcome, {self.username}!")
        welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_label.setStyleSheet("font-size: 20px; font-weight: bold; margin: 20px;")
        
        info_label = QLabel("You have successfully logged in!")
        info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        logout_button = QPushButton("Logout")
        logout_button.clicked.connect(self.logout)
        
        layout.addWidget(welcome_label)
        layout.addWidget(info_label)
        layout.addStretch()
        layout.addWidget(logout_button)
        
        self.setLayout(layout)
    
    def logout(self):
        self.logout_callback()
        self.close()