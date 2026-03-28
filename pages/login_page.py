from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def abrir(self):
        self.page.goto(self.base_url)

    def login(self, usuario: str, senha: str):
        self.page.get_by_label("Username").fill(usuario)
        self.page.get_by_label("Password").fill(senha)
        self.page.get_by_role("button", name="Sign In").click()
        # Playwright espera automaticamente a navegação completar
        self.page.wait_for_load_state("networkidle")

    def esta_com_erro(self) -> bool:
        return self.page.locator(".t-Alert--danger").is_visible()