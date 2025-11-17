import argparse
from core.encryptor import Encryptor
from core.decryptor import Decryptor
from core.key_manager import KeyManager

def main():
    parser = argparse.ArgumentParser(description="Secure File Encryptor")

    parser.add_argument("mode", choices=["encrypt", "decrypt", "rotate-key"], help="Mode operasi")
    parser.add_argument("-i", "--input", help="Input file path")
    parser.add_argument("-o", "--output", help="Output file path")

    args = parser.parse_args()

    if args.mode == "encrypt":
        enc = Encryptor()
        output = enc.encrypt_file(args.input, args.output)
        print(f"✔ File terenkripsi: {output}")

    elif args.mode == "decrypt":
        dec = Decryptor()
        output = dec.decrypt_file(args.input, args.output)
        print(f"✔ File terdekripsi: {output}")

    elif args.mode == "rotate-key":
        KeyManager.rotate_key()
        print("✔ Key baru berhasil dibuat (perlu re-encrypt semua file lama!)")

if __name__ == "__main__":
    main()
