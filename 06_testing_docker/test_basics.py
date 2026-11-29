"""pytest basics. The code under test is at the top; you write the tests.

    def test_add():
        assert add(1, 2) == 3

    @pytest.mark.parametrize("a, b, total", [(1, 2, 3), (0, 0, 0)])
    def test_add(a, b, total): ...          # runs once per row

    @pytest.fixture
    def account():                          # a test asks for it by argument name
        return Account(100)

    with pytest.raises(ValueError):
        int("abc")
"""

import pytest


def discount(price: float, percent: float) -> float:
    if not 0 <= percent <= 100:
        raise ValueError("percent must be 0 to 100")
    return round(price * (1 - percent / 100), 2)


class Account:
    def __init__(self, balance: int = 0) -> None:
        self.balance = balance

    def withdraw(self, amount: int) -> None:
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


def test_discount():
    """One normal case."""
    pytest.fail("TODO")


def test_discount_many_cases():
    """Add a parametrize decorator: include 0% and 100%."""
    pytest.fail("TODO")


def test_discount_rejects_bad_percent():
    """Use pytest.raises."""
    pytest.fail("TODO")


def test_withdraw():
    """Add an `account` fixture above and use it here."""
    pytest.fail("TODO")


def test_failed_withdraw_keeps_balance():
    pytest.fail("TODO")
