import requests

BARCODE_URL = "https://world.openfoodfacts.org/api/v0/product/"
SEARCH_URL = "https://world.openfoodfacts.org/cgi/search.pl"


def get_product_by_barcode(barcode):
    response = requests.get(f"{BARCODE_URL}{barcode}.json")

    if response.status_code == 200:
        return response.json()

    return {"message": "Unable to fetch product."}


def get_product_by_name(name):
    params = {
        "search_terms": name,
        "search_simple": 1,
        "json": 1
    }

    response = requests.get(SEARCH_URL, params=params)

    if response.status_code == 200:
        return response.json()

    return {"message": "Unable to fetch products."}