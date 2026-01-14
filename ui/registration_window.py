from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
import hashlib

class RegistrationWindow(QWidget):
    def __init__(self, db_manager, captcha_generator, validator, show_login):
        super().__init__()
        self.db_manager = db_manager
        self.captcha_generator = captcha_generator
        self.validator = validator
        self.show_login = show_login
        self.captcha_text = ""
        self.init_ui()
        self.generate_new_captcha()
    
    def init_ui(self):
        self.setWindowTitle("Registration")
        self.setGeometry(300, 300, 400, 500)
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Confirm password")
        self.confirm_password_input.setEchoMode(QLineEdit.EchoMode.Password)
        
        self.captcha_label = QLabel("CAPTCHA will appear here")
        self.captcha_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.captcha_label.setFont(QFont("Arial", 16))
        self.captcha_label.setStyleSheet("background-color: #f0f0f0; padding: 10px;")
        
        self.captcha_input = QLineEdit()
        self.captcha_input.setPlaceholderText("Enter CAPTCHA text")
        
        self.refresh_captcha_button = QPushButton("Refresh CAPTCHA")
        self.refresh_captcha_button.clicked.connect(self.generate_new_captcha)
        
        self.register_button = QPushButton("Register")
        self.register_button.clicked.connect(self.register_user)
        
        self.back_button = QPushButton("Back to Login")
        self.back_button.clicked.connect(self.show_login)
        
        self.status_label = QLabel("")
        self.status_label.setStyleSheet("color: red;")
        
        layout.addWidget(QLabel("Username:"))
        layout.addWidget(self.username_input)
        layout.addWidget(QLabel("Password:"))
        layout.addWidget(self.password_input)
        layout.addWidget(QLabel("Confirm Password:"))
        layout.addWidget(self.confirm_password_input)
        layout.addWidget(QLabel("CAPTCHA:"))
        layout.addWidget(self.captcha_label)
        layout.addWidget(self.captcha_input)
        layout.addWidget(self.refresh_captcha_button)
        layout.addWidget(self.register_button)
        layout.addWidget(self.back_button)
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
    
    def generate_new_captcha(self):
        self.captcha_text = self.captcha_generator.generate()
        self.captcha_label.setText(self.captcha_text)
        self.captcha_input.clear()
    
    def register_user(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        captcha_input = self.captcha_input.text().strip()
        
        self.status_label.setText("")
        
        valid_username, username_error = self.validator.validate_username(username)
        if not valid_username:
            self.status_label.setText(username_error)
            return
        
        valid_password, password_error = self.validator.validate_password(password)
        if not valid_password:
            self.status_label.setText(password_error)
            return
        
        passwords_match, match_error = self.validator.validate_passwords_match(password, confirm_password)
        if not passwords_match:
            self.status_label.setText(match_error)
            return
        
        if captcha_input != self.captcha_text:
            self.status_label.setText("Invalid CAPTCHA")
            self.generate_new_captcha()
            return
        
        if self.db_manager.user_exists(username):
            self.status_label.setText("Username already exists")
            return
        
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        try:
            self.db_manager.add_user(username, password_hash)
            self.status_label.setStyleSheet("color: green;")
            self.status_label.setText("Registration successful!")
            self.clear_form()
        except Exception as e:
            self.status_label.setText(f"Database error: {str(e)}")
    
    def clear_form(self):
        self.username_input.clear()
        self.password_input.clear()
        self.confirm_password_input.clear()
        self.captcha_input.clear()
        self.generate_new_captcha()