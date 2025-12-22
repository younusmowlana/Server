from cryptography.fernet import Fernet
from ..utils import appConfig


def encryptId(id):
    existing_key = appConfig.SECRET_KEY

    byte_key = existing_key.encode("utf-8")

    # Create a Fernet instance with the byte_key
    fernet = Fernet(byte_key)

    # Encrypt the data
    encrypted_data = fernet.encrypt(id.encode("utf-8"))

    return encrypted_data.decode("utf-8")


def decryptId(id):
    existing_key = appConfig.SECRET_KEY

    byte_key = existing_key.encode("utf-8")

    # Create a Fernet instance with the byte_key
    fernet = Fernet(byte_key)

    # Decrypt the data
    decrypted_data = fernet.decrypt(id.encode("utf-8"))

    return decrypted_data.decode("utf-8")
