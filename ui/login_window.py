from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
import hashlib

class LoginWindow(QWidget):
    def __init__(self, db_manager, on_login_success, show_registration):
        super().__init__()
        self.db_manager = db_manager
        self.on_login_success = on_login_success
        self.show_registration = show_registration
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("Login")
        self.setGeometry(300, 300, 400, 300)
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.login_button = QPushButton("Login")
        self.login_button.clicked.connect(self.login_user)
        
        self.register_button = QPushButton("Register")
        self.register_button.clicked.connect(self.show_registration)
        
        self.status_label = QLabel("")
        self.status_label.setStyleSheet("color: red;")
        
        layout.addWidget(QLabel("Username:"))
        layout.addWidget(self.username_input)
        layout.addWidget(QLabel("Password:"))
        layout.addWidget(self.password_input)
        layout.addWidget(self.login_button)
        layout.addWidget(self.register_button)
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
    
    def login_user(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        self.status_label.setText("")
        
        if not username or not password:
            self.status_label.setText("Please fill all fields")
            return
        
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        if self.db_manager.verify_user(username, password_hash):
            self.status_label.setStyleSheet("color: green;")
            self.status_label.setText("Login successful!")
            self.on_login_success(username)
        else:
            self.status_label.setText("Invalid username or password")
    
    def clear_form(self):
        self.username_input.clear()
        self.password_input.clear()
        self.status_label.setText("")