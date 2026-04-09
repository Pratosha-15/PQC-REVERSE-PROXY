import sys
import os
sys.path.append(os.path.dirname(__file__))
from flask import Flask, request
import requests
from pqc_crypto import encrypt_message

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def proxy():
    client_data = request.get_data(as_text=True)

    print("\n📩 Client request:")
    print(client_data)

    encrypted_data = encrypt_message(client_data)

    print("\n🔐 Encrypted data sent to cloud:")
    print(encrypted_data)

    response = requests.post(
        "http://localhost:5001/receive",
        json={"encrypted": encrypted_data}
    )

    return response.json()

if __name__ == "__main__":
    app.run(port=5000)