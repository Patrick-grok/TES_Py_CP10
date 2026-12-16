INSERT INTO customers (name) VALUES
    ('Анна'), ('Борис'), ('Вера'), ('Глеб');

INSERT INTO categories (name) VALUES
    ('Электроника'), ('Книги');

INSERT INTO products (name, price, category_id) VALUES
    ('Ноутбук',  1000, 1),
    ('Телефон',   500, 1),
    ('Наушники',  100, 1),
    ('Роман',      20, 2),
    ('Учебник',    40, 2);

INSERT INTO orders (customer_id, order_date) VALUES
    (1, CURRENT_DATE),
    (2, CURRENT_DATE),
    (1, CURRENT_DATE),
    (3, date_trunc('year', CURRENT_DATE) - INTERVAL '6 months'),
    (4, date_trunc('year', CURRENT_DATE) - INTERVAL '2 years');

INSERT INTO order_items (order_id, product_id, quantity) VALUES
    (1, 2, 1),
    (2, 1, 1), (2, 5, 2),
    (3, 5, 1),
    (4, 5, 1),
    (5, 2, 1);
