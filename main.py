import hashlib
import json

def encrypt_to_json(text, password):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 "
    key = hashlib.sha256(password.encode()).digest()
    encrypted = ""

    for i, char in enumerate(text.upper()):
        if char in alphabet:
            shift = key[i%len(key)]
            index = alphabet.find(char)
            encrypted += alphabet[(index+shift)%len(alphabet)]
        else:
            encrypted += char
    data = {"encrypted_message": encrypted}
    with open("encrypted_message.json", "w") as f:
        json.dump(data, f)
    print(f"Datei erstellt! Verschlüsselter Inhalt: {encrypted}")


msg = input("Geheime Nachricht: ")
pwd = input("256-Bit Passwort: ")
encrypt_to_json(msg, pwd)