from Crypto.Cipher import AES
import base64


KEY = b'1234567890123456'


def pad(s):

    while len(s)%16!=0:
        s+=" "

    return s


def encrypt(text):

    cipher=AES.new(
        KEY,
        AES.MODE_ECB
    )

    encrypted=cipher.encrypt(
        pad(
            str(text)
        ).encode()
    )

    return base64.b64encode(
        encrypted
    )


def decrypt(data):

    cipher=AES.new(
        KEY,
        AES.MODE_ECB
    )

    decoded=base64.b64decode(
        data
    )

    return cipher.decrypt(
        decoded
    ).decode()
