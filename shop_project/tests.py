"""Тесты-классы для функций магазина."""

from order import (
    get_delivery_price,
    get_discount,
    get_order_total,
    get_products_sum,
)
from testing_library import Test


class ProductsSumTest(Test):
    """Проверяет обычную стоимость товаров."""

    name = "Стоимость товаров"
    function_name = "get_products_sum"
    params = (15000, 3)
    expected = 45000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_products_sum(*self.params)


class ZeroQuantityTest(Test):
    """Проверяет нулевое количество."""

    name = "Нулевое количество"
    function_name = "get_products_sum"
    params = (15000, 0)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_products_sum(*self.params)


class FreeProductTest(Test):
    """Проверяет бесплатный товар."""

    name = "Бесплатный товар"
    function_name = "get_products_sum"
    params = (0, 5)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_products_sum(*self.params)


class DiscountTest(Test):
    """Проверяет скидку."""

    name = "Скидка 10 процентов"
    function_name = "get_discount"
    params = (100000, 10)
    expected = 10000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class NoDiscountTest(Test):
    """Проверяет отсутствие скидки."""

    name = "Без скидки"
    function_name = "get_discount"
    params = (100000, 0)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class FullDiscountTest(Test):
    """Проверяет полную скидку."""

    name = "Полная скидка"
    function_name = "get_discount"
    params = (100000, 100)
    expected = 100000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class DiscountRoundingTest(Test):
    """Проверяет округление скидки."""

    name = "Округление скидки"
    function_name = "get_discount"
    params = (999, 15)
    expected = 149

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class PaidDeliveryTest(Test):
    """Проверяет платную доставку."""

    name = "Платная доставка"
    function_name = "get_delivery_price"
    params = (499999,)
    expected = 30000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_delivery_price(*self.params)


class FreeDeliveryLimitTest(Test):
    """Проверяет порог бесплатной доставки."""

    name = "Порог бесплатной доставки"
    function_name = "get_delivery_price"
    params = (500000,)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_delivery_price(*self.params)


class FreeDeliveryTest(Test):
    """Проверяет доставку выше порога."""

    name = "Доставка выше порога"
    function_name = "get_delivery_price"
    params = (600000,)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_delivery_price(*self.params)


class OrderWithDiscountTest(Test):
    """Проверяет заказ со скидкой."""

    name = "Заказ со скидкой"
    function_name = "get_order_total"
    params = (200000, 3, 10)
    expected = 540000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_order_total(*self.params)


class DeliveryAfterDiscountTest(Test):
    """Проверяет доставку после скидки."""

    name = "Доставка после скидки"
    function_name = "get_order_total"
    params = (250000, 2, 10)
    expected = 480000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_order_total(*self.params)
