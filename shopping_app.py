import json
import uuid
from pathlib import Path


class ShoppingApp:
    def __init__(self):
        print("\nWelcome to the Demo Marketplace")

        self.base_path = Path("data")

        self.users_file = self.base_path / "users.json"
        self.products_file = self.base_path / "products.json"
        self.orders_file = self.base_path / "orders.json"

        self.admin_username = "admin"
        self.admin_password = "admin123"

        self.user_sessions = {}
        self.admin_sessions = {}

        self.categories = [
            "Boots",
            "Coats",
            "Jackets",
            "Caps"
        ]

    # ---------------- FILE HANDLING ---------------- #

    def load_json(self, file_path):
        with open(file_path, "r") as file:
            return json.load(file)

    def save_json(self, file_path, data):
        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    # ---------------- LOGIN ---------------- #

    def user_login(self, username, password):
        users = self.load_json(self.users_file)

        for user in users:
            if (
                user["username"] == username
                and user["password"] == password
            ):
                session_id = str(uuid.uuid4())
                self.user_sessions[session_id] = username
                return session_id

        return None

    def admin_login(self, username, password):
        if (
            username == self.admin_username
            and password == self.admin_password
        ):
            session_id = str(uuid.uuid4())
            self.admin_sessions[session_id] = username
            return session_id

        return None

    # ---------------- PRODUCTS ---------------- #

    def display_products(self):
        products = self.load_json(self.products_file)

        print("\nAvailable Products:")
        print("-" * 50)

        for product in products:
            print(
                f"ID: {product['id']} | "
                f"Name: {product['name']} | "
                f"Category: {product['category']} | "
                f"Price: ₹{product['price']}"
            )

    def search_product(self, keyword):
        products = self.load_json(self.products_file)

        results = []

        for product in products:
            if keyword.lower() in product["name"].lower():
                results.append(product)

        return results

    # ---------------- CART ---------------- #

    def add_to_cart(self, session_id, product_id, quantity=1):

        if session_id not in self.user_sessions:
            return "User not logged in."

        username = self.user_sessions[session_id]

        users = self.load_json(self.users_file)

        for user in users:
            if user["username"] == username:
                cart = user["cart"]

                product_id = str(product_id)

                if product_id in cart:
                    cart[product_id] += quantity
                else:
                    cart[product_id] = quantity

        self.save_json(self.users_file, users)

        return "Product added successfully."

    def view_cart(self, session_id):

        if session_id not in self.user_sessions:
            return "User not logged in."

        username = self.user_sessions[session_id]

        users = self.load_json(self.users_file)

        for user in users:
            if user["username"] == username:
                return user["cart"]

        return {}

    def remove_from_cart(self, session_id, product_id):

        if session_id not in self.user_sessions:
            return "User not logged in."

        username = self.user_sessions[session_id]

        users = self.load_json(self.users_file)

        for user in users:
            if user["username"] == username:
                cart = user["cart"]

                product_id = str(product_id)

                if product_id in cart:
                    del cart[product_id]
                    self.save_json(self.users_file, users)
                    return "Product removed."

        return "Product not found."

    # ---------------- CHECKOUT ---------------- #

    def checkout(self, session_id, payment_option):

        if session_id not in self.user_sessions:
            return "User not logged in."

        username = self.user_sessions[session_id]

        users = self.load_json(self.users_file)
        products = self.load_json(self.products_file)
        orders = self.load_json(self.orders_file)

        total_amount = 0
        user_cart = {}

        for user in users:
            if user["username"] == username:
                user_cart = user["cart"]

        for product_id, quantity in user_cart.items():
            for product in products:
                if product["id"] == int(product_id):
                    total_amount += (
                        product["price"] * quantity
                    )

        if total_amount == 0:
            return "Cart is empty."

        order = {
            "username": username,
            "cart": user_cart,
            "total_amount": total_amount,
            "payment_method": payment_option
        }

        orders.append(order)

        self.save_json(self.orders_file, orders)

        for user in users:
            if user["username"] == username:
                user["order_history"].append(order)
                user["cart"] = {}

        self.save_json(self.users_file, users)

        return (
            f"Order placed successfully! "
            f"Payment: {payment_option} "
            f"| Total: ₹{total_amount}"
        )

    # ---------------- ADMIN ---------------- #

    def add_product(
        self,
        session_id,
        name,
        category,
        price
    ):

        if session_id not in self.admin_sessions:
            return "Unauthorized access."

        products = self.load_json(self.products_file)

        new_id = max(
            [product["id"] for product in products],
            default=0
        ) + 1

        new_product = {
            "id": new_id,
            "name": name,
            "category": category,
            "price": price
        }

        products.append(new_product)

        self.save_json(self.products_file, products)

        return "Product added successfully."

    def remove_product(self, session_id, product_id):

        if session_id not in self.admin_sessions:
            return "Unauthorized access."

        products = self.load_json(self.products_file)

        updated_products = [
            product
            for product in products
            if product["id"] != product_id
        ]

        self.save_json(
            self.products_file,
            updated_products
        )

        return "Product removed successfully."

    def add_category(
        self,
        session_id,
        category
    ):

        if session_id not in self.admin_sessions:
            return "Unauthorized access."

        self.categories.append(category)

        return "Category added."

    def view_order_history(
        self,
        session_id
    ):

        if session_id not in self.user_sessions:
            return "User not logged in."

        username = self.user_sessions[session_id]

        users = self.load_json(self.users_file)

        for user in users:
            if user["username"] == username:
                return user["order_history"]

        return []