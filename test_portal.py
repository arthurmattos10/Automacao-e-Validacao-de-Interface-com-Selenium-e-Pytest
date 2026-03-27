import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import os

@pytest.fixture
def navegador():
    driver = webdriver.Chrome()

    caminho_arquivo = os.path.abspath("portal.html")
    driver.get(f"file:///{caminho_arquivo}")

    yield driver

    driver.quit()


# TESTE 1 - FORMULÁRIO
def test_preencher_formulario(navegador):
    driver = navegador

    assert driver.title == "Portal do Colaborador"

    driver.find_element(By.ID, "nome_usuario").send_keys("Arthur Teste")

    driver.find_element(By.ID, "email").send_keys("arthur@email.com")

    driver.find_element(By.ID, "btn-enviar").click()

    mensagem = driver.find_element(By.ID, "msg-sucesso")

    assert mensagem.is_displayed()
    assert mensagem.text == "Dados enviados com sucesso!"


# TESTE 2 - MOUSE
def test_acoes_avancadas_mouse(navegador):
    driver = navegador
    actions = ActionChains(driver)

    # Botão duplo clique
    botao_duplo = driver.find_element(By.ID, "btn-duplo")

    actions.double_click(botao_duplo).perform()

    assert botao_duplo.text == "Autorizado!"

    # Botão clique direito
    botao_direito = driver.find_element(By.ID, "btn-direito")

    actions.context_click(botao_direito).perform()

    assert botao_direito.text == "Menu Aberto!"


# TESTE 3 - TECLADO
def test_acoes_teclado(navegador):
    driver = navegador
    actions = ActionChains(driver)

    textarea = driver.find_element(By.ID, "obs")

    textarea.click()
    actions.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
    textarea.send_keys(Keys.BACKSPACE)

    novo_texto = "Teste automatizado finalizado."
    textarea.send_keys(novo_texto)

    valor = textarea.get_attribute("value")

    assert valor == novo_texto