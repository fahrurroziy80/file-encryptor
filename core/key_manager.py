from cryptography.fernet import Fernet
from config.settings import MASTER_KEY_PATH
import os

class KeyManager:
    @staticmethod
    def generate_key():
        """Generate and save a new encryption key."""
        key = Fernet.generate_key()
        with open(MASTER_KEY_PATH, "wb") as f:
            f.write(key)
        return key

    @staticmethod
    def load_key():
        """Load existing key or generate new one if missing."""
        if not os.path.exists(MASTER_KEY_PATH):
            return KeyManager.generate_key()

        with open(MASTER_KEY_PATH, "rb") as f:
            return f.read()

    @staticmethod
    def rotate_key():
        """Rotate encryption key (dangerous unless re-encrypting data)."""
        return KeyManager.generate_key()
