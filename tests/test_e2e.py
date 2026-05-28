import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


def test_compra_e2e():

    BASE_URL = os.getenv("BASE_URL", "http://127.0.0.1:8000")

    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    try:
        driver.get(BASE_URL)

        produto = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "input-produto"))
        )

        cartao = driver.find_element(By.ID, "input-cartao")
        botao = driver.find_element(By.ID, "btn-comprar")

        produto.send_keys("teclado")
        cartao.send_keys("1111222233334444")

        botao.click()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.ID, "mensagem"),
                "Compra aprovada com sucesso!"
            )
        )

        mensagem = driver.find_element(By.ID, "mensagem")

        assert "Compra aprovada com sucesso!" in mensagem.text

    finally:
        driver.quit()