import csv

products = []


def display_menu():
    print("\n" + "=" * 50)
    print("      INVENTORY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")


def add_product():

    print("\nADD PRODUCT")

    product_id = input("Enter Product ID: ")

    for product in products:
        if product["id"] == product_id:
            print("This ID already exists.")
            return

    name = input("Enter Product Name: ")
    category = input("Enter Category: ")

    quantity = int(input("Enter Quantity: "))
    while quantity < 0:
        print("Quantity must be positive.")
        quantity = int(input("Enter Quantity: "))

    price = float(input("Enter Price: "))
    while price < 0:
        print("Price must be positive.")
        price = float(input("Enter Price: "))

    product = {
        "id": product_id,
        "name": name,
        "category": category,
        "quantity": quantity,
        "price": price
    }

    products.append(product)

    save_products()

    print("Product added successfully.")


def view_products():

    print("\nPRODUCT LIST")

    if len(products) == 0:
        print("No products found.")
        return

    count = 1

    for product in products:

        print("---------------------------")
        print("Product", count)
        print("ID:", product["id"])
        print("Name:", product["name"])
        print("Category:", product["category"])
        print("Quantity:", product["quantity"])
        print("Price:", product["price"])

        count += 1 

def search_product():

    search_id = input("Enter Product ID: ")

    for product in products:

        if product["id"] == search_id:

            print("\nProduct Found")
            print("-------------------------")
            print("ID:", product["id"])
            print("Name:", product["name"])
            print("Category:", product["category"])
            print("Quantity:", product["quantity"])
            print("Price:", product["price"])

            return

    print("Product not found.")

def update_product():

    update_id = input("Enter Product ID: ")

    for product in products:

        if product["id"] == update_id:

            print("\nProduct Found")
            print("Current Name:", product["name"])
            print("Current Category:", product["category"])
            print("Current Quantity:", product["quantity"])
            print("Current Price:", product["price"])

            print("\nPress Enter if you don't want to change a value.")

            name = input("New Name: ")
            if name != "":
                product["name"] = name

            category = input("New Category: ")
            if category != "":
                product["category"] = category

            quantity = input("New Quantity: ")
            if quantity != "":
                product["quantity"] = int(quantity)

            price = input("New Price: ")
            if price != "":
                product["price"] = float(price)

            save_products()

            print("\nProduct updated successfully.")

            return

    print("Product not found.")

def delete_product():

    delete_id = input("Enter Product ID: ")

    for product in products:

        if product["id"] == delete_id:

            print("\nProduct Found")
            print("-------------------------")
            print("ID:", product["id"])
            print("Name:", product["name"])
            print("Category:", product["category"])
            print("Quantity:", product["quantity"])
            print("Price:", product["price"])

            confirm = input("\nAre you sure you want to delete this product? (Y/N): ")

            if confirm == "Y" or confirm == "y":

                products.remove(product)
                save_products()
                print("Product deleted successfully.")

            else:
                print("Deletion cancelled.")

            return
        
    

    print("Product not found.")

def save_products():

    with open("inventory.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["id", "name", "category", "quantity", "price"])

        for product in products:
                 writer.writerow([
                  product["id"],
                 product["name"],
                 product["category"],
                 product["quantity"],
                 product["price"]
                 ])
def load_products():

    products.clear()

    try:

        with open("inventory.csv", "r") as file:

            reader = csv.DictReader(file)

            for row in reader:

                product = {
                    "id": row["id"],
                    "name": row["name"],
                    "category": row["category"],
                    "quantity": int(row["quantity"]),
                    "price": float(row["price"])
                }

                products.append(product)

    except FileNotFoundError:

        pass

load_products()

while True:

    display_menu()

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_products()

    elif choice == "3":
        search_product()

    elif choice == "4":
        update_product()

    elif choice == "5":
        delete_product()
    elif choice == "6":
        print("Goodbye.")
        break

    else:
        print("Invalid option.")


