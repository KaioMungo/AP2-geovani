import sqlite3
import os

def test_estoque_reduzido_apos_compra(client):

    response = client.post(
        "/api/comprar",
        json={
            "produto": "mouse",
            "cartao": "9999"
        }
    )

    assert response.status_code == 200

    conn = sqlite3.connect(os.environ["DB_PATH"])

    produto = conn.execute(
        "SELECT estoque FROM produtos WHERE nome = 'mouse'"
    ).fetchone()

    conn.close()

    assert produto[0] == 4