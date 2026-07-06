from unittest.mock import patch

from api import get_product_by_barcode


@patch("requests.get")
def test_openfoodfacts(mock_get):

    mock_get.return_value.status_code = 200

    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Organic Almond Milk"
        }
    }

    response = get_product_by_barcode("123")

    assert response["status"] == 1