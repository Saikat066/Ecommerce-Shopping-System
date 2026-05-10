import uuid
from database import execute_query


class ShoppingApp:

    def __init__(self):

        print("\nWelcome to Demo Marketplace")

        self.admin_username = "admin"
        self.admin_password = "admin123"

        self.user_sessions = {}
        self.admin_sessions = {}

    # ---------- USER LOGIN ---------- #

    def user_login(
        self,
        username,
        password
    ):

        query = """
        SELECT * FROM users
        WHERE username=%s
        AND password=%s
        """

        values = (
            username,
            password
        )

        result = execute_query(
            query,
            values
        )

        if result:

            session_id = str(
                uuid.uuid4()
            )

            self.user_sessions[
                session_id
            ] = username

            return session_id

        return None

    # ---------- ADMIN LOGIN ---------- #

    def admin_login(
        self,
        username,
        password
    ):

        if (
            username ==
            self.admin_username
            and
            password ==
            self.admin_password
        ):

            session_id = str(
                uuid.uuid4()
            )

            self.admin_sessions[
                session_id
            ] = username

            return session_id

        return None

    # ---------- PRODUCTS ---------- #

    def display_products(
        self
    ):

        query = """
        SELECT * FROM products
        """

        products = execute_query(
            query
        )

        print(
            "\nAvailable Products"
        )
        print("-" * 50)

        if not products:

            print(
                "No products found."
            )

            return

        for product in products:

            print(
                f"ID: {product['id']} | "
                f"Name: {product['name']} | "
                f"Category: {product['category']} | "
                f"Price: ₹{product['price']}"
            )

    def search_product(
        self,
        keyword
    ):

        query = """
        SELECT * FROM products
        WHERE name LIKE %s
        """

        value = (
            "%" +
            keyword +
            "%",
        )

        return execute_query(
            query,
            value
        )

    # ---------- ADMIN PRODUCT ---------- #

    def add_product(
        self,
        session_id,
        name,
        category,
        price
    ):

        if (
            session_id
            not in
            self.admin_sessions
        ):

            return (
                "Unauthorized access."
            )

        query = """
        INSERT INTO products
        (name, category, price)
        VALUES (%s, %s, %s)
        """

        values = (
            name,
            category,
            price
        )

        execute_query(
            query,
            values
        )

        return (
            "Product added successfully."
        )

    def remove_product(
        self,
        session_id,
        product_id
    ):

        if (
            session_id
            not in
            self.admin_sessions
        ):

            return (
                "Unauthorized access."
            )

        query = """
        DELETE FROM products
        WHERE id=%s
        """

        execute_query(
            query,
            (product_id,)
        )

        return (
            "Product removed successfully."
        )

    # ---------- CART ---------- #

    def add_to_cart(
        self,
        session_id,
        product_id,
        quantity
    ):

        if (
            session_id
            not in
            self.user_sessions
        ):

            return (
                "User not logged in."
            )

        username = (
            self.user_sessions[
                session_id
            ]
        )

        query = """
        INSERT INTO cart
        (username,
        product_id,
        quantity)
        VALUES
        (%s, %s, %s)
        """

        values = (
            username,
            product_id,
            quantity
        )

        execute_query(
            query,
            values
        )

        return (
            "Product added to cart."
        )

    def view_cart(
        self,
        session_id
    ):

        if (
            session_id
            not in
            self.user_sessions
        ):

            return []

        username = (
            self.user_sessions[
                session_id
            ]
        )

        query = """
        SELECT
        cart.id,
        products.name,
        products.price,
        cart.quantity

        FROM cart

        JOIN products
        ON cart.product_id =
        products.id

        WHERE
        cart.username=%s
        """

        return execute_query(
            query,
            (username,)
        )

    def remove_from_cart(
        self,
        session_id,
        cart_id
    ):

        query = """
        DELETE FROM cart
        WHERE id=%s
        """

        execute_query(
            query,
            (cart_id,)
        )

        return (
            "Removed from cart."
        )