"""pytest basics: plain asserts, parametrize, fixtures and expected exceptions.

The code under test is at the top of the file.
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


@pytest.fixture
def account():
    return Account(100)


def test_discount():
    assert discount(200, 25) == 150


@pytest.mark.parametrize("percent, expected", [(0, 80), (50, 40), (100, 0)])
def test_discount_many_cases(percent, expected):
    assert discount(80, percent) == expected


def test_discount_rejects_bad_percent():
    with pytest.raises(ValueError):
        discount(100, 101)


def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 70


def test_failed_withdraw_keeps_balance(account):
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.balance == 100
