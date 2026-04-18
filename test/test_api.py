from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_get_weather():
    response = client.get("/weather/2")

    assert response.status_code == 200
    data = response.json()

    assert data == {'day': 2, 'max': 79, 'min': 63}


def test_wrong_date():
    response = client.get("/weather/99")

    data = response.json()
    assert data["detail"] == "Day not found"


def test_get_scores():
    response = client.get("/football/Newcastle")

    assert response.status_code == 200
    data = response.json()

    assert data == {'team': 'Newcastle', 'for': 74, 'against': 52}


def test_wrong_team():
    response = client.get("/football/Mouse")

    data = response.json()
    assert data["detail"] == "Team not found"