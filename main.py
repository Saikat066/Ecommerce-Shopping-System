from shopping_app import ShoppingApp


app = ShoppingApp()


def user_menu(session_id):
    while True:
        print("\n========== USER MENU ==========")
        print("1. View Products")
        print("2. Search Product")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Remove Product from Cart")
        print("6. Checkout")
        print("7. View Order History")
        print("8. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            app.display_products()

        elif choice == "2":
            keyword = input("Enter product name: ")
            results = app.search_product(keyword)

            if results:
                for product in results:
                    print(product)
            else:
                print("No products found.")

        elif choice == "3":
            product_id = int(
                input("Enter Product ID: ")
            )

            quantity = int(
                input("Enter quantity: ")
            )

            print(
                app.add_to_cart(
                    session_id,
                    product_id,
                    quantity
                )
            )

        elif choice == "4":
            print(app.view_cart(session_id))

        elif choice == "5":
            product_id = int(
                input("Enter Product ID: ")
            )

            print(
                app.remove_from_cart(
                    session_id,
                    product_id
                )
            )

        elif choice == "6":
            print("\nPayment Methods")
            print("1. UPI")
            print("2. PayPal")
            print("3. Net Banking")

            payment_choice = input(
                "Select option: "
            )

            payment_method = {
                "1": "UPI",
                "2": "PayPal",
                "3": "Net Banking"
            }.get(payment_choice)

            print(
                app.checkout(
                    session_id,
                    payment_method
                )
            )

        elif choice == "7":
            history = app.view_order_history(
                session_id
            )

            print("\nOrder History:")
            print(history)

        elif choice == "8":
            print("Logged out successfully.")
            break

        else:
            print("Invalid choice.")


def admin_menu(session_id):
    while True:
        print("\n========== ADMIN MENU ==========")
        print("1. View Products")
        print("2. Add Product")
        print("3. Remove Product")
        print("4. Add Category")
        print("5. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            app.display_products()

        elif choice == "2":
            name = input("Product Name: ")
            category = input("Category: ")
            price = int(input("Price: "))

            print(
                app.add_product(
                    session_id,
                    name,
                    category,
                    price
                )
            )

        elif choice == "3":
            product_id = int(
                input("Product ID: ")
            )

            print(
                app.remove_product(
                    session_id,
                    product_id
                )
            )

        elif choice == "4":
            category = input(
                "New Category: "
            )

            print(
                app.add_category(
                    session_id,
                    category
                )
            )

        elif choice == "5":
            print("Admin logged out.")
            break

        else:
            print("Invalid choice.")


while True:

    print("\n========== MAIN MENU ==========")
    print("1. User Login")
    print("2. Admin Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        username = input("Username: ")
        password = input("Password: ")

        session = app.user_login(
            username,
            password
        )

        if session:
            print(
                "User login successful."
            )

            user_menu(session)

        else:
            print(
                "Invalid username or password."
            )

    elif choice == "2":
        username = input("Admin Username: ")
        password = input("Admin Password: ")

        session = app.admin_login(
            username,
            password
        )

        if session:
            print(
                "Admin login successful."
            )

            admin_menu(session)

        else:
            print(
                "Invalid admin credentials."
            )

    elif choice == "3":
        print("Thank you.")
        break

    else:
        print("Invalid choice.")