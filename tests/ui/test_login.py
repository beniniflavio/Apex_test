import pytest
from pages.login_page import LoginPage

@pytest.mark.ui
class TestLogin:

    def test_login_valido(self, page, config):
        login = LoginPage(page, config["url"])
        login.abrir()
        login.login(config["user"], config["password"])

        # Verifica que saiu da tela de login
        assert "/apex/f?" in page.url or "home" in page.url.lower()

    def test_login_senha_errada(self, page, config):
        login = LoginPage(page, config["url"])
        login.abrir()
        login.login(config["user"], "senha_errada_123")

        assert login.esta_com_erro(), "Deveria exibir mensagem de erro"

    def test_login_campos_vazios(self, page, config):
        login = LoginPage(page, config["url"])
        login.abrir()
        login.login("", "")

        assert login.esta_com_erro(), "Deveria bloquear login com campos vazios"