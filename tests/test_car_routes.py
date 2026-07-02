from playwright.sync_api import Page, expect

def test_get_cars(db_connection, page: Page, test_web_address):
    db_connection.seed("seeds/cars_store.sql")

    page.goto(f"http://{test_web_address}/cars")

    cars_list = page.locator("li")

    expect(cars_list).to_have_text([
        "Mazda - MX5",
        "Porsche - 911",
        "Mini - Cooper",
        "Chevrolet - Camaro 1988"
    ])

def test_get_cars_api(db_connection, page: Page, test_web_address, web_client):
    response = web_client.get('/api/cars')

    assert response.status_code == 200
    assert response.json == [
            {
                "id": 1,
                "make": "Mazda",
                "model": "MX5"
            },
            {
                "id": 2,
                "make": "Porsche",
                "model": "911"
            },
            {
                "id": 3,
                "make": "Mini",
                "model": "Cooper"
            },
            {
                "id": 4,
                "make": "Chevrolet",
                "model": "Camaro 1988"
            }
        ]