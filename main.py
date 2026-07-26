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


while True:

    display_menu()

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_products()

    elif choice == "3":
        print("Search Product - Coming Soon")

    elif choice == "4":
        print("Update Product - Coming Soon")

    elif choice == "5":
        print("Delete Product - Coming Soon")

    elif choice == "6":
        print("Goodbye.")
        break

    else:
        print("Invalid option.")