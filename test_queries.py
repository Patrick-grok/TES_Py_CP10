from decimal import Decimal

import queries as q

def rows(db, sql):
    return db.execute(sql).fetchall()

def test_customers_this_month(db):
    assert rows(db, q.CUSTOMERS_THIS_MONTH) == [
        ("Борис", Decimal("1080.00")),
        ("Анна", Decimal("540.00")),
    ]


def test_previous_month_is_not_counted(db):
    order_id = db.execute(
        "INSERT INTO orders (customer_id, order_date) "
        "VALUES (3, date_trunc('month', CURRENT_DATE) - INTERVAL '1 day') RETURNING id"
    ).fetchone()[0]
    db.execute("INSERT INTO order_items VALUES (%s, 1, 1)", (order_id,))
    names = [name for name, _ in rows(db, q.CUSTOMERS_THIS_MONTH)]
    assert "Вера" not in names


def test_products_above_category_avg(db):
    assert rows(db, q.PRODUCTS_ABOVE_CATEGORY_AVG) == [
        ("Учебник", Decimal("40.00")),
        ("Ноутбук", Decimal("1000.00")),
    ]


def test_electronics_orders(db):
    ids = [order_id for order_id, _ in rows(db, q.ELECTRONICS_ORDERS)]
    assert ids == [5, 1, 2]


def test_customers_without_orders_last_year(db):
    assert rows(db, q.CUSTOMERS_WITHOUT_ORDERS_LAST_YEAR) == [
        ("Анна",), ("Борис",), ("Глеб",),
    ]


def test_never_ordered_products(db):
    assert rows(db, q.NEVER_ORDERED_PRODUCTS) == [("Наушники",), ("Роман",)]
