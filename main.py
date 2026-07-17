from preprocessing import preprocess
from model import train
from encryption import encrypt
from mqtt import send


def main():

    
    # Step 1 : Load Dataset
    print("\nLoading Dataset")

    df = preprocess("data/mqttteeb.csv")

    
    print(df.head())

    # Step 2 : Train Model
    print("\nTraining Model\n")

    model = train(df)        

   

    # Step 3 : Select First Packet
    packet = df.iloc[0]

    print("Selected MQTT Packet:\n")
    print(packet)

    # Step 4 : Encrypt
    encrypted_packet = encrypt(packet.to_dict())

    print("\nEncrypted Packet:\n")
    print(encrypted_packet)

    # Step 5 : Send using MQTT
    print("\nSending Packet...")

    send(encrypted_packet)

    print("\nPacket Sent Successfully!")

    print("\nProject Finished Successfully")


if __name__ == "__main__":
    main()
