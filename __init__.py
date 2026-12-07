from ..utils.database import get_db


def _serialize_product(row):
    if row is None:
        return None
    product = dict(row)
    product["price"] = float(product["price"])
    return product


def list_products():
    with get_db().cursor() as cursor:
        cursor.execute(
            "SELECT id, name, description, price, category, brand "
            "FROM products ORDER BY id"
        )
        return [_serialize_product(row) for row in cursor.fetchall()]


def get_product(product_id):
    with get_db().cursor() as cursor:
        cursor.execute(
            "SELECT id, name, description, price, category, brand "
            "FROM products WHERE id = %s",
            (product_id,),
        )
        return _serialize_product(cursor.fetchone())


def create_product(product):
    connection = get_db()
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO products (name, description, price, category, brand) "
            "VALUES (%s, %s, %s, %s, %s)",
            (
                product["name"],
                product["description"],
                product["price"],
                product["category"],
                product["brand"],
            ),
        )
        product_id = cursor.lastrowid
    connection.commit()
    return get_product(product_id)


def update_product(product_id, product):
    connection = get_db()
    with connection.cursor() as cursor:
        cursor.execute(
            "UPDATE products SET name = %s, description = %s, price = %s, "
            "category = %s, brand = %s WHERE id = %s",
            (
                product["name"],
                product["description"],
                product["price"],
                product["category"],
                product["brand"],
                product_id,
            ),
        )
    connection.commit()
    return get_product(product_id)


def delete_product(product_id):
    connection = get_db()
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
    connection.commit()
