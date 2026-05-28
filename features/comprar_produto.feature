Feature: Compra de Produto

  Scenario: Compra realizada com sucesso
    Dado que existe um produto com estoque
    Quando eu realizar a compra
    Então a compra deve ser aprovada