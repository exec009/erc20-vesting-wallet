import pytest
from brownie import Token, Wei, accounts, reverts
import shared

@pytest.fixture
def token():
    return shared.deploy()

def test_moreTransfer(token):
    for vestingType in shared.Addresses.All:
        vestingAddress = shared.Addresses.All[vestingType]
        if(vestingAddress.initialBalance == 0):
            continue
        _pass = False
        try:
            token.transfer(accounts[1], vestingAddress.initialBalance + 1, { 'from': vestingAddress.address })
        except:
            _pass = True
        assert _pass, "More balance was transferred " + vestingType

def test_basicTransferAll(token):
    balance = 0
    for vestingType in shared.Addresses.All:
        vestingAddress = shared.Addresses.All[vestingType]
        if(vestingAddress.initialBalance == 0):
            continue
        token.transfer(accounts[1], vestingAddress.initialBalance, { 'from': vestingAddress.address })
        assert token.balanceOf(vestingAddress.address) == 0
        balance += vestingAddress.initialBalance
        assert token.balanceOf(accounts[1]) == balance
    assert token.balanceOf(accounts[1]) == balance
    token.transfer(accounts[4], balance, { 'from': accounts[1] })
    assert token.balanceOf(accounts[1]) == 0
    assert token.balanceOf(accounts[4]) == Wei(balance)

def test_basicTransfer(token):
    token.transfer(accounts[1], shared.Addresses.seed.initialBalance, { 'from': shared.Addresses.seed.address })
    assert token.balanceOf(shared.Addresses.seed.address) == 0
    assert token.balanceOf(accounts[1]) == shared.Addresses.seed.initialBalance

def test_1basicTransfer(token):
    test_basicTransfer(token)
    token.transfer(accounts[2], shared.Addresses.seed.initialBalance, { 'from': accounts[1] })
    assert token.balanceOf(accounts[1]) == 0
    assert token.balanceOf(accounts[2]) == shared.Addresses.seed.initialBalance

def test_2basicTransfer(token):
    test_1basicTransfer(token)
    token.transfer(accounts[3], shared.Addresses.seed.initialBalance, { 'from': accounts[2] })
    assert token.balanceOf(accounts[2]) == 0
    assert token.balanceOf(accounts[3]) == (shared.Addresses.seed.initialBalance)
    shared.tokenSupplyTest(token)
