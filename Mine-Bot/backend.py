# backend.py
from flask import Flask

app = Flask(__name__)

@app.route('/endpoint', methods=['GET'])
def abrir_servidor():
    print("Recebido pedido para abrir o servidor!")
    return "Servidor será aberto!", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)