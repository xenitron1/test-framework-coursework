"""Тесты для функций магазина."""

from order import (
    get_delivery_price,
    get_discount,
    get_order_total,
    get_products_sum,
)
from testing_library import Test, TestCase


@Test(name="Стоимость товаров", params=(15000, 3), expected=45000)
def check_products_sum(price, quantity):
    """Проверяет обычную стоимость товаров."""
    return get_products_sum(price, quantity)


class ZeroQuantityTest(TestCase):
    """Проверяет нулевое количество."""

    name = "Нулевое количество"
    function_name = "get_products_sum"
    params = (15000, 0)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_products_sum(*self.params)


class FreeProductTest(TestCase):
    """Проверяет бесплатный товар."""

    name = "Бесплатный товар"
    function_name = "get_products_sum"
    params = (0, 5)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_products_sum(*self.params)


class DiscountTest(TestCase):
    """Проверяет скидку."""

    name = "Скидка 10 процентов"
    function_name = "get_discount"
    params = (100000, 10)
    expected = 10000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class NoDiscountTest(TestCase):
    """Проверяет отсутствие скидки."""

    name = "Без скидки"
    function_name = "get_discount"
    params = (100000, 0)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class FullDiscountTest(TestCase):
    """Проверяет полную скидку."""

    name = "Полная скидка"
    function_name = "get_discount"
    params = (100000, 100)
    expected = 100000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class DiscountRoundingTest(TestCase):
    """Проверяет округление скидки."""

    name = "Округление скидки"
    function_name = "get_discount"
    params = (999, 15)
    expected = 149

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_discount(*self.params)


class PaidDeliveryTest(TestCase):
    """Проверяет платную доставку."""

    name = "Платная доставка"
    function_name = "get_delivery_price"
    params = (499999,)
    expected = 30000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_delivery_price(*self.params)


class FreeDeliveryLimitTest(TestCase):
    """Проверяет порог бесплатной доставки."""

    name = "Порог бесплатной доставки"
    function_name = "get_delivery_price"
    params = (500000,)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_delivery_price(*self.params)


class FreeDeliveryTest(TestCase):
    """Проверяет доставку выше порога."""

    name = "Доставка выше порога"
    function_name = "get_delivery_price"
    params = (600000,)
    expected = 0

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_delivery_price(*self.params)


class OrderWithDiscountTest(TestCase):
    """Проверяет заказ со скидкой."""

    name = "Заказ со скидкой"
    function_name = "get_order_total"
    params = (200000, 3, 10)
    expected = 540000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_order_total(*self.params)


class DeliveryAfterDiscountTest(TestCase):
    """Проверяет доставку после скидки."""

    name = "Доставка после скидки"
    function_name = "get_order_total"
    params = (250000, 2, 10)
    expected = 480000

    def test(self):
        """Вызывает проверяемую функцию."""
        return get_order_total(*self.params)
