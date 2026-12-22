import pytest
from decimal import Decimal
from tracker import add_transaction


def test_add_valid_expense():
    transactions = []
    add_transaction(transactions, "expense", Decimal("50"), "Transport", "2026-12-23")
    assert len(transactions) == 1
    assert transactions[0]["kind"] == "expense"
    assert transactions[0]["amount"] == Decimal("50")
    assert transactions[0]["category"] == "Transport"
    assert transactions[0]["date"] == "2026-12-23"


def test_negative_amount_fails():
    transactions = []
    with pytest.raises(ValueError):
        add_transaction(transactions, "expense", Decimal("-50"), "Transport", "2026-12-23")


def test_wrong_kind_fails():
    transactions = []
    with pytest.raises(ValueError):
        add_transaction(transactions, "invalid", Decimal("50"), "Transport", "2026-12-23")