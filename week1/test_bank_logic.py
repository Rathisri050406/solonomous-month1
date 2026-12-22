
import pytest
from bank_logic import deposit, withdraw

def test_deposit_adds_amount():
    assert deposit(1000, 500) == 1500

def test_withdraw_subtracts_amount():
    assert withdraw(1000, 500) == 500

def test_deposit_negative_fails():
    with pytest.raises(ValueError):
        deposit(1000, -500)
def test_withdraw_exact_balance():
    assert withdraw(1000, 1000) == 0
def test_withdraw_too_much_fails():
    with pytest.raises(ValueError):
        withdraw(1000, 5000)


    
    