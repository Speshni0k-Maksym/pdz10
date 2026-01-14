import random
import string

class CaptchaGenerator:
    @staticmethod
    def generate():
        characters = string.ascii_letters + string.digits
        captcha_text = ''.join(random.choice(characters) for _ in range(6))
        return captcha_text