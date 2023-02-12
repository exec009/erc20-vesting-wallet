import pytest
from brownie import Token, accounts, reverts
import shared

@pytest.fixture
def token():
    return shared.deploy()

def test_balanceOf(token):
    assert token.balanceOf(accounts[0]) == 0
    for vestingType in shared.Addresses.All:
        vestingAddress = shared.Addresses.All[vestingType]
        assert token.balanceOf(vestingAddress.address) == vestingAddress.initialBalance, "Failed For " + vestingType
        assert token.getLockedBalance(vestingAddress.address) == vestingAddress.totalBalance - vestingAddress.initialBalance, "Failed For " + vestingType
