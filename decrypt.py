from encryption import decrypt

def on_message(client, userdata, msg):

    print("Encrypted:")

    print(msg.payload)

    print()

    print("Decrypted:")

    print(
        decrypt(msg.payload)
    )
