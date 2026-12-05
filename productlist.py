products = [
    {"id": 101, "name": "Laptop", "price": 40000}, 
    {"id": 102, "name": "Mouse", "price": 500},
    {"id": 103, "name": "Keyboard", "price": 1200},
]
def get_product_details(product_id):
    """Find and display one product using its product ID."""
    for product in products:
        if product["id"] == product_id:
            print("Product ID:", product["id"])
            print("Product Name:", product["name"])
            print("Product Price:", product["price"])
            return

    print("Product not found")
