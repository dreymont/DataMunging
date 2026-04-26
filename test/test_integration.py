import httpx

def test_health(server):
    response = httpx.get("http://localhost:8000/health")
    assert response.status_code == 200

def test_get_weather(server):
    response = httpx.get("http://localhost:8000/weather/2")
    assert response.status_code == 200

def test_get_scores(server):
    response = httpx.get("http://localhost:8000/football/Newcastle")
    assert response.status_code == 200

def test_wrong_date(server):
    response = httpx.get("http://localhost:8000/weather/99")
    assert response.status_code == 404

def test_wrong_team(server):
    response = httpx.get("http://localhost:8000/football/Mouse")
    assert response.status_code == 404