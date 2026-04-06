from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# crear base de datos
def init_db():
    conn = sqlite3.connect("ventas.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS pedidos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT,
        total REAL,
        detalle TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/pedido", methods=["POST"])
def guardar_pedido():
    data = request.json

    carrito = data["carrito"]
    total = data["total"]

    detalle = ", ".join([p["nombre"] for p in carrito])
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect("ventas.db")
    c = conn.cursor()

    c.execute("INSERT INTO pedidos(fecha,total,detalle) VALUES(?,?,?)",
              (fecha,total,detalle))

    conn.commit()
    conn.close()

    return jsonify({"status":"ok"})

if __name__ == "__main__":
    app.run(debug=True)