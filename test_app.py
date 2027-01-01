import pytest
from app import app, MODELS


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


@pytest.mark.parametrize("url", ["/", "/models", "/about", "/contact", "/experience"])
def test_page_loads(client, url):
    assert client.get(url).status_code == 200


def test_unknown_page_returns_404(client):
    assert client.get("/missing").status_code == 404


def test_models_page_lists_every_car(client):
    html = client.get("/models").get_data(as_text=True)
    for car in MODELS:
        assert car["name"] in html


def test_contact_preselects_model(client):
    html = client.get("/contact?model=i7").get_data(as_text=True)
    assert 'value="i7" selected' in html


def test_form_thanks_the_visitor(client):
    response = client.post("/contact", data={"name": "Arun", "email": "a@example.com", "model": "m4"})
    assert "Thanks, Arun" in response.get_data(as_text=True)


def test_blank_name_shows_form_again(client):
    html = client.post("/contact", data={"name": "   "}).get_data(as_text=True)
    assert "<form" in html


def test_name_is_escaped(client):
    html = client.post("/contact", data={"name": "<b>x</b>"}).get_data(as_text=True)
    assert "<b>x</b>" not in html
