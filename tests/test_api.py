from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_root_endpoint():
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_get_jobs_city_and_query():
    resp = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert all(j["city"] == "Pune" for j in data)
    assert all("analyst" in j["title"].lower() for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)


def test_get_jobs_city_alias_and_fresher_only_false():
    fresher_resp = client.get("/jobs", params={"city": "bangalore"})
    all_resp = client.get("/jobs", params={"city": "bangalore", "fresher_only": "false"})
    assert fresher_resp.status_code == 200
    assert all_resp.status_code == 200
    assert all(j["city"] == "Bengaluru" for j in fresher_resp.json())
    assert len(all_resp.json()) >= len(fresher_resp.json())
