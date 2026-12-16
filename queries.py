CUSTOMERS_THIS_MONTH = """
SELECT c.name, SUM(oi.quantity * p.price) AS total
FROM customers c
JOIN orders o       ON o.customer_id = c.id
JOIN order_items oi ON oi.order_id = o.id
JOIN products p     ON p.id = oi.product_id
WHERE o.order_date >= date_trunc('month', CURRENT_DATE)
  AND o.order_date <  date_trunc('month', CURRENT_DATE) + INTERVAL '1 month'
GROUP BY c.id, c.name
ORDER BY total DESC, c.name
"""

PRODUCTS_ABOVE_CATEGORY_AVG = """
SELECT name, price
FROM (
    SELECT name, price, AVG(price) OVER (PARTITION BY category_id) AS avg_price
    FROM products
) t
WHERE price > avg_price
ORDER BY price, name
"""

ELECTRONICS_ORDERS = """
SELECT o.id, o.order_date
FROM orders o
WHERE EXISTS (
    SELECT 1
    FROM order_items oi
    JOIN products p    ON p.id = oi.product_id
    JOIN categories ca ON ca.id = p.category_id
    WHERE oi.order_id = o.id AND ca.name = 'Электроника'
)
ORDER BY o.order_date, o.id
"""

CUSTOMERS_WITHOUT_ORDERS_LAST_YEAR = """
SELECT c.name
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.id
      AND o.order_date >= date_trunc('year', CURRENT_DATE) - INTERVAL '1 year'
      AND o.order_date <  date_trunc('year', CURRENT_DATE)
)
ORDER BY c.name
"""

NEVER_ORDERED_PRODUCTS = """
SELECT p.name
FROM products p
WHERE NOT EXISTS (SELECT 1 FROM order_items oi WHERE oi.product_id = p.id)
ORDER BY p.name
"""
