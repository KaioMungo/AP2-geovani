from unittest.mock import Mock
from main import app, get_gateway

def test_listar_produtos(client):

    response = client.get("/api/produtos")

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0
    assert "nome" in data[0]
    assert "preco" in data[0]
    assert "estoque" in data[0]

def test_compra_com_sucesso(client):

    response = client.post(
        "/api/comprar",
        json={
            "produto": "teclado",
            "cartao": "1111222233334444",
            "cupom": "GEEK20"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "sucesso"
    assert data["valor_pago"] == 160.0

def test_produto_inexistente(client):

    response = client.post(
        "/api/comprar",
        json={
            "produto": "cadeira",
            "cartao": "123"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Produto não encontrado"

def test_produto_sem_estoque(client):

    response = client.post(
        "/api/comprar",
        json={
            "produto": "monitor",
            "cartao": "123"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Sem estoque"

def test_gateway_recusado(client):

    gateway_mock = Mock()
    gateway_mock.cobrar.return_value = False

    app.dependency_overrides[get_gateway] = lambda: gateway_mock

    response = client.post(
        "/api/comprar",
        json={
            "produto": "mouse",
            "cartao": "9999"
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Pagamento recusado pelo Gateway."

    app.dependency_overrides = {}