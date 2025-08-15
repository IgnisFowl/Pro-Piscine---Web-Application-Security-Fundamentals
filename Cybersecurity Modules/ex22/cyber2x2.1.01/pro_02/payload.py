from Crypto.Cipher import AES
import os, base64

# Ajuste a chave para ter exatamente 16 bytes (AES-128)
SECRET_KEY = b"this_is_key_you_"  # 16 bytes

def gerar_senha_cifrada(senha):
    iv = os.urandom(16)
    cipher = AES.new(SECRET_KEY, AES.MODE_CBC, iv)
    # Padding PKCS#7
    pad_len = 16 - (len(senha) % 16)
    padded = senha.encode() + bytes([pad_len] * pad_len)
    encrypted = cipher.encrypt(padded)
    return base64.b64encode(iv + encrypted).decode()

print(gerar_senha_cifrada("1234"))
