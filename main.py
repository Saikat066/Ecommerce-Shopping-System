from shopping_app import ShoppingApp

app = ShoppingApp()


def user_menu(session_id):

    while True:

        print("\n========== USER MENU ==========")
        print("1. View Products")
        print("2. Search Product")
        print("3. Add To Cart")
        print("4. View Cart")
        print("5. Remove From Cart")
        print("6. Logout")

        choice = input(
            "Enter choice: "
        )

        # View Products
        if choice == "1":

            app.display_products()

        # Search Product
        elif choice == "2":

            keyword = input(
                "Enter product name: "
            )

            results = (
                app.search_product(
                    keyword
                )
            )

            print("\nResults")
            print("-" * 50)

            if results:

                for product in results:

                    print(
                        f"ID: {product['id']} | "
                        f"Name: {product['name']} | "
                        f"Category: {product['category']} | "
                        f"Price: ₹{product['price']}"
                    )

            else:

                print(
                    "No product found."
                )

        # Add To Cart
        elif choice == "3":

            product_id = int(
                input(
                    "Enter Product ID: "
                )
            )

            quantity = int(
                input(
                    "Enter Quantity: "
                )
            )

            message = (
                app.add_to_cart(
                    session_id,
                    product_id,
                    quantity
                )
            )

            print(message)

        # View Cart
        elif choice == "4":

            cart_items = (
                app.view_cart(
                    session_id
                )
            )

            print("\nYour Cart")
            print("-" * 50)

            if cart_items:

                for item in cart_items:

                    print(
                        f"Cart ID: {item['id']} | "
                        f"Product: {item['name']} | "
                        f"Price: ₹{item['price']} | "
                        f"Quantity: {item['quantity']}"
                    )

            else:

                print(
                    "Cart is empty."
                )

        # Remove From Cart
        elif choice == "5":

            cart_id = int(
                input(
                    "Enter Cart ID: "
                )
            )

            message = (
                app.remove_from_cart(
                    session_id,
                    cart_id
                )
            )

            print(message)

        # Logout
        elif choice == "6":

            print(
                "Logged out successfully."
            )

            break

        else:

            print(
                "Invalid choice."
            )


def admin_menu(session_id):

    while True:

        print("\n========== ADMIN MENU ==========")
        print("1. View Products")
        print("2. Add Product")
        print("3. Remove Product")
        print("4. Logout")

        choice = input(
            "Enter choice: "
        )

        # View Products
        if choice == "1":

            app.display_products()

        # Add Product
        elif choice == "2":

            name = input(
                "Product Name: "
            )

            category = input(
                "Category: "
            )

            price = float(
                input(
                    "Price: "
                )
            )

            message = (
                app.add_product(
                    session_id,
                    name,
                    category,
                    price
                )
            )

            print(message)

        # Remove Product
        elif choice == "3":

            product_id = int(
                input(
                    "Enter Product ID: "
                )
            )

            message = (
                app.remove_product(
                    session_id,
                    product_id
                )
            )

            print(message)

        # Logout
        elif choice == "4":

            print(
                "Admin logged out."
            )

            break

        else:

            print(
                "Invalid choice."
            )


while True:

    print("\n========== MAIN MENU ==========")
    print("1. User Login")
    print("2. Admin Login")
    print("3. Exit")

    choice = input(
        "Enter choice: "
    )

    # User Login
    if choice == "1":

        username = input(
            "Username: "
        )

        password = input(
            "Password: "
        )

        session = (
            app.user_login(
                username,
                password
            )
        )

        if session:

            print(
                "User login successful!"
            )

            user_menu(
                session
            )

        else:

            print(
                "Invalid username or password."
            )

    # Admin Login
    elif choice == "2":

        username = input(
            "Admin Username: "
        )

        password = input(
            "Admin Password: "
        )

        session = (
            app.admin_login(
                username,
                password
            )
        )

        if session:

            print(
                "Admin login successful!"
            )

            admin_menu(
                session
            )

        else:

            print(
                "Invalid admin credentials."
            )

    # Exit
    elif choice == "3":

        print(
            "Thank you."
        )

        break

    else:

        print(
            "Invalid choice."
        )