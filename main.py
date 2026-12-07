
# MarketMate AI
# Smart Business Management System

print("================================")
print("       WELCOME TO MARKETMATE AI")
print("================================")

products = {}

def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    products[name] = {
        "price": price,
        "quantity": quantity
    }

    print("Product added successfully!")

def view_products():
    print("\n--- PRODUCT INVENTORY ---")

    if not products:
        print("No products available.")
        return

    for name, details in products.items():
        print("Product:", name)
        print("Price: ₹", details["price"])
        print("Quantity:", details["quantity"])
        print("----------------------")

def search_product():
    name = input("Enter product to search: ")

    if name in products:
        print("Product found:", name)
        print(products[name])
    else:
        print("Product not found.")

while True:
    print("\n1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        search_product()
    elif choice == "4":
        print("Thank you for using MarketMate AI!")
        break
    else:
        print("Invalid choice. Try again.")
