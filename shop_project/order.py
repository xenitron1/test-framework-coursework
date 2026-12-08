"""Функции отдельного проекта расчёта стоимости заказа.

Денежные суммы задаются целыми числами в копейках.
"""


def get_products_sum(price, quantity):
    """Возвращает стоимость товаров без скидки."""
    if price < 0 or quantity < 0:
        raise ValueError("Цена и количество не могут быть отрицательными")
    return price * quantity


def get_discount(amount, percent):
    """Возвращает скидку в копейках с округлением вниз."""
    if amount < 0 or not 0 <= percent <= 100:
        raise ValueError("Некорректная сумма или процент скидки")
    return amount * percent // 100


def get_delivery_price(amount):
    """Возвращает стоимость доставки: бесплатно от 5000 рублей."""
    if amount < 0:
        raise ValueError("Сумма не может быть отрицательной")
    return 0 if amount >= 500000 else 30000


def get_order_total(price, quantity, percent):
    """Возвращает итог с учётом скидки и доставки после скидки."""
    amount = get_products_sum(price, quantity)
    amount_with_discount = amount - get_discount(amount, percent)
    return amount_with_discount + get_delivery_price(amount_with_discount)
