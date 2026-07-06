from flask import Flask, jsonify, request

from inventory import inventory
from api import get_product_by_barcode, get_product_by_name

app = Flask(__name__)


@app.route("/")
def home():
    return {"message": "Inventory API Running"}


@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory)


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):

    for item in inventory:

        if item["id"] == item_id:
            return jsonify(item)

    return jsonify({"message": "Item not found"}), 404


@app.route("/inventory", methods=["POST"])
def add_item():

    data = request.get_json()

    data["id"] = len(inventory) + 1

    inventory.append(data)

    return jsonify(data), 201


@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):

    data = request.get_json()

    for item in inventory:

        if item["id"] == item_id:

            item.update(data)

            return jsonify(item)

    return jsonify({"message": "Item not found"}), 404


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):

    for item in inventory:

        if item["id"] == item_id:

            inventory.remove(item)

            return jsonify({"message": "Item deleted"})

    return jsonify({"message": "Item not found"}), 404


@app.route("/search/barcode/<barcode>")
def barcode(barcode):

    return jsonify(get_product_by_barcode(barcode))


@app.route("/search/name/<name>")
def name(name):

    return jsonify(get_product_by_name(name))


if __name__ == "__main__":
    app.run(debug=True)