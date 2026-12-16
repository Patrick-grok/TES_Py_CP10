КТ 10. SQL-запросы к PostgreSQL, тестовый отчёт

## Запросы и результаты на тестовых данных:

Клиенты с заказами в текущем месяце, по убыванию суммы. Приём: JOIN + GROUP BY + SUM, диапазон date_trunc('month'). Результат: Борис 1080, Анна 540.
Продукты дороже средней цены по категории, по возрастанию цены. Приём: оконная функция AVG() OVER (PARTITION BY category_id). Результат: Учебник 40, Ноутбук 1000.
Заказы с товарами из «Электроники», по дате. Приём: EXISTS, чтобы заказ не повторялся. Результат: заказы 5, 1, 2.
Клиенты без заказов в прошлом году, по алфавиту. Приём: NOT EXISTS, диапазон date_trunc('year'). Результат: Анна, Борис, Глеб.
Продукты, которые ни разу не заказывали, по названию. Приём: NOT EXISTS. Результат: Наушники, Роман.


## Рекомендации по улучшению:

Добавить индексы на orders(customer_id), orders(order_date), order_items(product_id) и products(category_id). PostgreSQL сам не создаёт индексы на внешние ключи.
Хранить в order_items цену на момент покупки. Сейчас сумма считается по текущей цене товара, поэтому после смены цены суммы старых заказов изменятся.
Сохранить ограничения целостности: NOT NULL, CHECK (price >= 0), CHECK (quantity > 0), UNIQUE на название категории.
На больших объёмах проверять планы запросов через EXPLAIN ANALYZE и добавлять составные индексы под частые фильтры.


## Результаты прогона

```
test_queries.py::test_customers_this_month PASSED                        [ 16%]
test_queries.py::test_previous_month_is_not_counted PASSED               [ 33%]
test_queries.py::test_products_above_category_avg PASSED                 [ 50%]
test_queries.py::test_electronics_orders PASSED                          [ 66%]
test_queries.py::test_customers_without_orders_last_year PASSED          [ 83%]
test_queries.py::test_never_ordered_products PASSED                      [100%]
============================== 6 passed in 4.21s ==============================
```
