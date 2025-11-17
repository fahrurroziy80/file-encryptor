from cryptography.fernet import Fernet
from core.key_manager import KeyManager
from core.utils import file_exists

class Decryptor:
    def __init__(self):
        self.key = KeyManager.load_key()
        self.cipher = Fernet(self.key)

    def decrypt_file(self, input_path, output_path=None):
        if not file_exists(input_path):
            raise FileNotFoundError("Input file tidak ditemukan.")

        if output_path is None:
            if input_path.endswith(".encrypted"):
                output_path = input_path.replace(".encrypted", "")
            else:
                output_path = input_path + ".decrypted"

        with open(input_path, "rb") as f:
            encrypted_data = f.read()

        decrypted = self.cipher.decrypt(encrypted_data)

        with open(output_path, "wb") as f:
            f.write(decrypted)

        return output_path
