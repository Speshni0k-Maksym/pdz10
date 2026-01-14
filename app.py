import sys
from PyQt6.QtWidgets import QApplication
from database import Database
from captcha import CaptchaGenerator
from validators import Validator
from ui.registration_window import RegistrationWindow
from ui.login_window import LoginWindow
from ui.main_window import MainWindow

class App:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.database = Database()
        self.captcha_generator = CaptchaGenerator()
        self.validator = Validator()
        
        self.current_user = None
        
        self.login_window = LoginWindow(
            self.database,
            self.on_login_success,
            self.show_registration
        )
        
        self.registration_window = RegistrationWindow(
            self.database,
            self.captcha_generator,
            self.validator,
            self.show_login
        )
        
        self.main_window = None
    
    def show_login(self):
        self.registration_window.hide()
        self.login_window.clear_form()
        self.login_window.show()
    
    def show_registration(self):
        self.login_window.hide()
        self.registration_window.clear_form()
        self.registration_window.show()
    
    def on_login_success(self, username):
        self.current_user = username
        self.login_window.hide()
        self.main_window = MainWindow(username, self.logout)
        self.main_window.show()
    
    def logout(self):
        self.current_user = None
        if self.main_window:
            self.main_window.close()
            self.main_window = None
        self.login_window.show()
    
    def run(self):
        self.login_window.show()
        sys.exit(self.app.exec())
    
    def cleanup(self):
        self.database.close()

application = App()
try:
    application.run()
finally:
    application.cleanup()