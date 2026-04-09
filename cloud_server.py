from flask import Flask, request

app = Flask(__name__)

@app.route('/receive', methods=['POST'])
def receive():
    data = request.json
    print("\n🔐 Cloud received encrypted data:")
    print(data)

    return {"status": "Data received securely"}

if __name__ == "__main__":
    app.run(port=5001)