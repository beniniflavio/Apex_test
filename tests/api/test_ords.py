import pytest

@pytest.mark.api
class TestOrds:

    def test_endpoint_retorna_200(self, api_session, config):
        url = f"{config['ords_url']}/seu_endpoint/"
        response = api_session.get(url)
        assert response.status_code == 200

    def test_resposta_tem_items(self, api_session, config):
        url = f"{config['ords_url']}/seu_endpoint/"
        response = api_session.get(url)
        data = response.json()
        assert "items" in data
        assert len(data["items"]) > 0

    def test_post_cria_registro(self, api_session, config):
        url = f"{config['ords_url']}/seu_endpoint/"
        payload = {"campo1": "valor1", "campo2": "valor2"}
        response = api_session.post(url, json=payload)
        assert response.status_code in (200, 201)