import pytest
from fastapi.testclient import TestClient
from main import app
from storage import lost_items, found_items

client = TestClient(app)

sample = {
    'item_name': 'Backpack',
    'category': 'Bag',
    'brand': 'Skybags',
    'color': 'Black',
    'location': 'Library',
    'date': '2026-12-10',
    'description': 'Black backpack with two zippers'
}


@pytest.fixture(autouse=True)
def clear_storage():
    lost_items.clear()
    found_items.clear()
    yield
    lost_items.clear()
    found_items.clear()


def test_home():
    response = client.get('/')
    assert response.status_code == 200
    assert 'text/html' in response.headers['content-type']
    assert 'Smart Lost &amp; Found Matching System' in response.text
    assert 'id="item-form"' in response.text
    assert 'id="matches"' in response.text
    assert client.get('/docs').status_code == 200
    assert len(client.get('/openapi.json').json()['paths']) == 6


@pytest.mark.parametrize('path', ['/lost-items/', '/found-items/'])
def test_item_crud(path):
    created = client.post(path, json=sample)
    assert created.status_code == 201
    item_id = created.json()['id']
    url = f'{path}{item_id}'
    assert client.get(path).json() == [created.json()]
    assert client.get(url).json() == created.json()
    updated = client.put(url, json={**sample, 'color': 'Blue'})
    assert updated.status_code == 200
    assert updated.json()['color'] == 'Blue'
    assert client.delete(url).status_code == 200
    assert client.get(url).status_code == 404
    assert client.put(url, json=sample).status_code == 404
    assert client.delete(url).status_code == 404
    assert client.get(path).json() == []


@pytest.mark.parametrize('path', ['/lost-items/', '/found-items/'])
def test_validation(path):
    assert client.post(path, json={}).status_code == 422
    assert client.post(path, json={**sample, 'date': 'wrong'}).status_code == 422
    assert client.post(path, json={**sample, 'brand': '   '}).status_code == 422


def test_matching_and_integration():
    lost_id = client.post('/lost-items/', json=sample).json()['id']
    url = f'/matches/{lost_id}'
    assert client.get(url).json() == []

    possible = client.post('/found-items/', json={**sample, 'location': 'Canteen', 'color': 'Blue'}).json()
    strong = client.post('/found-items/', json={**sample, 'brand': 'skyBAGS', 'date': '2026-12-11'}).json()
    exact = client.post('/found-items/', json=sample).json()
    client.post('/found-items/', json={**sample, 'category': 'Phone', 'brand': 'Other', 'location': 'Canteen'})

    response = client.get(url)
    assert response.status_code == 200
    matches = response.json()
    assert [match['score'] for match in matches] == [100, 85, 60]
    assert [match['found_item']['id'] for match in matches] == [exact['id'], strong['id'], possible['id']]
    assert [match['status'] for match in matches] == ['Strong potential match', 'Strong potential match', 'Possible match']
    client.delete(f"/found-items/{exact['id']}")
    assert [match['score'] for match in client.get(url).json()] == [85, 60]
    client.delete(f'/lost-items/{lost_id}')
    assert client.get(url).status_code == 404


def test_unknown_lost_item():
    assert client.get('/matches/999999').status_code == 404
