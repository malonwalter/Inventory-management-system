import requests

BASE = "http://127.0.0.1:5000"


def view_inventory():
    response = requests.get(BASE + "/inventory")
    print(response.json())


def add_item():

    product_name = input("Product Name: ")
    brand = input("Brand: ")
    barcode = input("Barcode: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))
    ingredients = input("Ingredients: ")

    data = {
        "product_name": product_name,
        "brand": brand,
        "barcode": barcode,
        "price": price,
        "stock": stock,
        "ingredients": ingredients
    }

    response = requests.post(BASE + "/inventory", json=data)

    print(response.json())


def update_item():

    item_id = input("ID: ")

    stock = int(input("New Stock: "))

    response = requests.patch(
        BASE + "/inventory/" + item_id,
        json={"stock": stock}
    )

    print(response.json())


def delete_item():

    item_id = input("ID: ")

    response = requests.delete(BASE + "/inventory/" + item_id)

    print(response.json())


def search_barcode():

    barcode = input("Barcode: ")

    response = requests.get(BASE + "/search/barcode/" + barcode)

    print(response.json())


while True:

    print("\nInventory System")
    print("1 View Inventory")
    print("2 Add Item")
    print("3 Update Item")
    print("4 Delete Item")
    print("5 Search OpenFoodFacts")
    print("6 Exit")

    choice = input("Choice: ")

    if choice == "1":
        view_inventory()

    elif choice == "2":
        add_item()

    elif choice == "3":
        update_item()

    elif choice == "4":
        delete_item()

    elif choice == "5":
        search_barcode()

    elif choice == "6":
        break

    else:
        print("Invalid option")