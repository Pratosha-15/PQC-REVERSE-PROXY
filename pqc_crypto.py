from cryptography.fernet import Fernet

# Simulating PQC encryption using symmetric encryption
key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt_message(message):
    return cipher.encrypt(message.encode()).decode()

def decrypt_message(ciphertext):
    return cipher.decrypt(ciphertext.encode()).decode() 