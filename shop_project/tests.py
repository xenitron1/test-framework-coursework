"""Проверки функций магазина через библиотеку курсового проекта."""

from testing_library import Test
from order import (
    get_delivery_price,
    get_discount,
    get_order_total,
    get_products_sum,
)


def get_tests():
    """Возвращает тесты функций магазина."""
    return [
        Test("Стоимость товаров", get_products_sum, (15000, 3), 45000),
        Test("Нулевое количество", get_products_sum, (15000, 0), 0),
        Test("Бесплатный товар", get_products_sum, (0, 5), 0),
        Test("Скидка 10 процентов", get_discount, (100000, 10), 10000),
        Test("Без скидки", get_discount, (100000, 0), 0),
        Test("Полная скидка", get_discount, (100000, 100), 100000),
        Test("Округление скидки", get_discount, (999, 15), 149),
        Test("Платная доставка", get_delivery_price, (499999,), 30000),
        Test("Порог бесплатной доставки", get_delivery_price, (500000,), 0),
        Test("Доставка выше порога", get_delivery_price, (600000,), 0),
        Test("Заказ со скидкой", get_order_total, (200000, 3, 10), 540000),
        Test("Доставка после скидки", get_order_total, (250000, 2, 10), 480000),
    ]
