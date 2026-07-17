from encryption import encrypt
from encryption import decrypt


text="Hello MQTT"

enc=encrypt(text)

print(enc)

dec=decrypt(enc)

print(dec)
