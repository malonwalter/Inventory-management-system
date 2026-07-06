from app import app

client = app.test_client()


def test_get_inventory():
    response = client.get("/inventory")
    assert response.status_code == 200


def test_post_inventory():
    response = client.post(
        "/inventory",
        json={
            "product_name": "Milk",
            "brand": "Brookside",
            "barcode": "111111",
            "price": 200,
            "stock": 20,
            "ingredients": "Milk"
        }
    )

    assert response.status_code == 201