import re

class Validator:
    @staticmethod
    def validate_username(username):
        if len(username) < 4:
            return False, "Username must be at least 4 characters long"
        if not re.match("^[a-zA-Z0-9_]+$", username):
            return False, "Username can only contain letters, numbers and underscores"
        return True, ""
    
    @staticmethod
    def validate_password(password):
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        if not re.search("[a-z]", password):
            return False, "Password must contain at least one lowercase letter"
        if not re.search("[A-Z]", password):
            return False, "Password must contain at least one uppercase letter"
        if not re.search("[0-9]", password):
            return False, "Password must contain at least one digit"
        return True, ""
    
    @staticmethod
    def validate_passwords_match(password, confirm_password):
        return password == confirm_password, "Passwords do not match"