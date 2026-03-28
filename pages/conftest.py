import pytest
import requests
from dotenv import load_dotenv
import os
from playwright.sync_api import sync_playwright

load_dotenv()

APEX_URL    = os.getenv("APEX_URL")
APEX_USER   = os.getenv("APEX_USER")
APEX_PASS   = os.getenv("APEX_PASS")
ORDS_URL    = os.getenv("ORDS_BASE_URL")

# --- fixtures de config ---

@pytest.fixture(scope="session")
def config():
    return {
        "url":      APEX_URL,
        "user":     APEX_USER,
        "password": APEX_PASS,
        "ords_url": ORDS_URL,
    }

# --- fixtures de UI ---

@pytest.fixture(scope="session")
def browser_context():
    """Abre o browser uma vez por sessão de testes."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # headless=True em CI
        context = browser.new_context()
        yield context
        browser.close()

@pytest.fixture
def page(browser_context):
    """Cada teste recebe uma aba limpa."""
    page = browser_context.new_page()
    yield page
    page.close()

# --- fixtures de API ---

@pytest.fixture(scope="session")
def api_session(config):
    """Sessão HTTP reutilizada em todos os testes de API."""
    session = requests.Session()
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json",
    })
    # Se ORDS usar autenticação básica:
    session.auth = (config["user"], config["password"])
    yield session