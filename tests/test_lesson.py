import pytest
import sys
import os
from app import app

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture
def client():
    app.config['TESTING'] = True
    return app.test_client()


# =========================
# Q1 - Notícia
# =========================
def test_q1_noticia(client):
    response = client.get('/noticia')

    assert response.status_code == 200, "❌ Q1: A rota /noticia não está funcionando"

    html = response.data.decode().lower()

    assert '<img' in html, "❌ Q1: A página não contém uma tag <img>"
    assert 'spacex' in html, "❌ Q1: A imagem spacex.webp não foi incluída corretamente"


# =========================
# Q2 - Login
# =========================
def test_q2_login(client):
    response = client.get('/login')

    assert response.status_code == 200, "❌ Q2: A rota /login não está funcionando"

    html = response.data.decode().lower()

    assert '<link' in html, "❌ Q2: O CSS não foi incluído"
    assert 'signin' in html, "❌ Q2: O arquivo signin.css não foi referenciado"


# =========================
# Q3 - Área restrita
# =========================
def test_q3_lock(client):
    response = client.get('/arearestrita/lock')

    assert response.status_code == 200, "❌ Q3: Problema na rota /arearestrita/lock"

    html = response.data.decode().lower()

    assert '<img' in html, "❌ Q3: Não há imagem sendo exibida"
    assert 'lock' in html, "❌ Q3: Cadeado fechado não está sendo exibido"


def test_q3_unlock(client):
    response = client.get('/arearestrita/unlock')

    assert response.status_code == 200, "❌ Q3: Problema na rota /arearestrita/unlock"

    html = response.data.decode().lower()

    assert 'unlock' in html, "❌ Q3: Cadeado aberto não está sendo exibido"


# =========================
# Q4 - Tema
# =========================
def test_q4_dark(client):
    response = client.get('/tema/dark')

    assert response.status_code == 200, "❌ Q4: Rota /tema/dark não funciona"

    html = response.data.decode().lower()

    assert '<link' in html, "❌ Q4: CSS não foi incluído"
    assert 'dark' in html, "❌ Q4: dark.css não está sendo carregado"


def test_q4_light(client):
    response = client.get('/tema/light')

    assert response.status_code == 200, "❌ Q4: Rota /tema/light não funciona"

    html = response.data.decode().lower()

    assert 'light' in html, "❌ Q4: light.css não está sendo carregado"


# =========================
# Q5 - Galeria
# =========================
def test_q5_galeria_1(client):
    response = client.get('/galeria/1')

    assert response.status_code == 200, "❌ Q5: Rota /galeria/1 não funciona"

    html = response.data.decode().lower()

    assert '<img' in html, "❌ Q5: Nenhuma imagem exibida"
    assert '1.' in html, "❌ Q5: Imagem 1 não foi carregada"


def test_q5_galeria_6(client):
    response = client.get('/galeria/6')

    html = response.data.decode().lower()

    assert '6.' in html, "❌ Q5: Imagem 6 não foi carregada"


def test_q5_css(client):
    response = client.get('/galeria/1')

    html = response.data.decode().lower()

    assert '<link' in html, "❌ Q5: CSS da galeria não foi incluído"
    assert 'galeria' in html, "❌ Q5: galeria.css não foi referenciado"