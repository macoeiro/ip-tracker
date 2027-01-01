from flask import Flask, request, render_template_string
import os
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Registro de acesso</h2>
    <p>Ao continuar, seu IP público será registrado
    e enviado ao administrador pelo Discord.</p>
    <form action="/registrar" method="POST">
        <button>Concordo e continuar</button>
    </form>
    """

@app.route("/registrar", methods=["POST"])
def registrar():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    webhook = os.getenv("DISCORD_WEBHOOK")

    if webhook:
        requests.post(webhook, json={
            "content": f"Novo acesso autorizado. IP: {ip}"
        })

    return "Registro realizado com sucesso."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 10000)))
