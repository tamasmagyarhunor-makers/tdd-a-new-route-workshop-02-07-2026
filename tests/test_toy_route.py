def test_get_toys_api(db_connection, web_client):
    db_connection.seed("seeds/toys.sql")
    response = web_client.get('/api/toys')

    assert response.status_code == 200

def test_get_toys_api_list_of_toys(db_connection, web_client):
    db_connection.seed("seeds/toys.sql")
    response = web_client.get('/api/toys')

    assert response.json == [
        {
            "id": 1,
            "name": "Teddy",
            "colour": "brown"
        },
        {
            "id": 2,
            "name": "ball",
            "colour": "pink"
        },
        {
            "id": 3,
            "name": "Barbie",
            "colour": "white"
        }
    ]