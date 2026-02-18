class Product:
    def __init__(self, product_id, name, category, size, price, stock):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.size = size
        self.price = price
        self.stock = stock


products = []


def add_product():
    product_id = int(input("Enter Product ID: "))
    name = input("Enter Product Name: ")
    category = input("Enter Category (Shirt/Pant/etc): ")
    size = input("Enter Size (S/M/L/XL): ")
    price = float(input("Enter Price: "))
    stock = int(input("Enter Stock Quantity: "))

    product = Product(product_id, name, category, size, price, stock)
    products.append(product)

    print("✅ Product added successfully!\n")


def view_products():
    if not products:
        print("❌ No products available.\n")
        return

    print("\nAvailable Products:")
    for p in products:
        print(f"ID: {p.product_id} | Name: {p.name} | Category: {p.category} | "
              f"Size: {p.size} | Price: {p.price:.2f} | Stock: {p.stock}")
    print()


def update_stock():
    product_id = int(input("Enter Product ID: "))

    for p in products:
        if p.product_id == product_id:
            new_stock = int(input("Enter New Stock Quantity: "))
            p.stock = new_stock
            print("✅ Stock updated successfully!\n")
            return

    print("❌ Product not found!\n")


def sell_product():
    product_id = int(input("Enter Product ID: "))

    for p in products:
        if p.product_id == product_id:
            quantity = int(input("Enter Quantity to Sell: "))

            if quantity > p.stock:
                print("❌ Not enough stock!\n")
            else:
                p.stock -= quantity
                total = quantity * p.price
                print(f"✅ Sale successful! Total: {total:.2f}\n")
            return

    print("❌ Product not found!\n")


def main():
    while True:
        print("===== CLOTHING MANAGEMENT SYSTEM =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Update Stock")
        print("4. Sell Product")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            update_stock()
        elif choice == "4":
            sell_product()
        elif choice == "5":
            print("Thank you! 👋")
            break
        else:
            print("❌ Invalid choice!\n")


if __name__ == "__main__":
    main()
