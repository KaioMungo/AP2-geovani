from pytest_bdd import scenarios, given, when, then

scenarios("../features/comprar_produto.feature")

@given("que existe um produto com estoque")
def produto():
    return {
        "nome": "teclado",
        "estoque": 10
    }

@when("eu realizar a compra")
def comprar(produto):
    produto["estoque"] -= 1
    return produto

@then("a compra deve ser aprovada")
def validar(produto):
    assert produto["estoque"] == 9