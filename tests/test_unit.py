from unittest.mock import Mock
from main import calcular_desconto, processar_pedido

def test_calcular_desconto_com_cupom():
    valor = calcular_desconto(100, "GEEK20")
    assert valor == 80

def test_calcular_desconto_sem_cupom():
    valor = calcular_desconto(100, "")
    assert valor == 100

def test_processar_pedido_sucesso():
    gateway_mock = Mock()
    gateway_mock.cobrar.return_value = True

    resultado = processar_pedido(
        100,
        "123456",
        gateway_mock
    )

    gateway_mock.cobrar.assert_called_once_with("123456", 100)

    assert resultado == "Compra aprovada!"

def test_processar_pedido_gateway_recusado():
    gateway_mock = Mock()
    gateway_mock.cobrar.return_value = False

    try:
        processar_pedido(100, "123456", gateway_mock)
    except ValueError as e:
        assert str(e) == "Pagamento recusado pelo Gateway."

def test_processar_pedido_valor_invalido():
    gateway_mock = Mock()

    try:
        processar_pedido(0, "123456", gateway_mock)
    except ValueError as e:
        assert str(e) == "O valor deve ser maior que zero."