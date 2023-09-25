from time import sleep
import pytest
from brownie import Token, Wei, accounts, reverts
import shared
from datetime import datetime

@pytest.fixture
def token():
    return shared.deploy()

def test_cliff(token):
    assert token.getReleaseableBalance(shared.Addresses.seed.address) == 0
    return
    _pass = False
    try:
        token.startCliff({'from': accounts[1]})
    except:
        _pass = True
    assert _pass, "called via non admin"

def test_vesting1(token):
    return
    token.startCliff({'from': accounts[0]})
    assert token.getReleaseableBalance(shared.Addresses.seed.address) == 0

def test_vesting2(token):
    test_vesting1(token)
    token.changeCliffTime(86400 * 60)
    for vestingType in shared.Addresses.All:
        vestingAddress = shared.Addresses.All[vestingType]
        assert token.getReleaseableBalance(vestingAddress.address) == vestingAddress.totalBalance - vestingAddress.initialBalance, "Failed For " + vestingType
        assert token.balanceOf(vestingAddress.address) == vestingAddress.initialBalance, "Failed For " + vestingType
        token.releaseBalance({'from': vestingAddress.address})
        assert token.balanceOf(vestingAddress.address) == vestingAddress.totalBalance, "Failed For " + vestingType
        assert token.getLockedBalance(vestingAddress.address) == 0, "Failed For " + vestingType
        token.transfer(accounts[1], vestingAddress.totalBalance, { 'from': vestingAddress.address })
    assert token.balanceOf(accounts[1]) == shared.supply
    shared.tokenSupplyTest(token)

def test_vesting3(token):
    test_vesting1(token)
    token.changeCliffTime(86400 * 0)
    for vestingType in shared.Addresses.All:
        vestingAddress = shared.Addresses.All[vestingType]
        assert token.getReleaseableBalance(vestingAddress.address) == vestingAddress.totalBalance - vestingAddress.initialBalance, "Failed For " + vestingType
        assert token.balanceOf(vestingAddress.address) == vestingAddress.initialBalance, "Failed For " + vestingType
        _pass = False
        try:
            token.releaseBalance({'from': accounts[1]})
        except:
            _pass = True
        assert _pass, "Release called from invalid address " + vestingType
        token.releaseBalance({'from': vestingAddress.address})
        assert token.balanceOf(vestingAddress.address) == vestingAddress.totalBalance, "Failed For " + vestingType
        assert token.getLockedBalance(vestingAddress.address) == 0, "Failed For " + vestingType
        token.transfer(accounts[1], vestingAddress.totalBalance, { 'from': vestingAddress.address })
    assert token.balanceOf(accounts[1]) == shared.supply
    shared.tokenSupplyTest(token)

def test_vesting4(token):
    test_vesting1(token)
    token.changeCliffTime(int(datetime.now().timestamp()) - (12 * 30 * 86400 - 10))
    v = shared.Addresses.seed
    assert token.getReleaseableBalance(v.address) == 0
    token.changeCliffTime(int(datetime.now().timestamp()) - (14 * 30 * 86400))
    assert token.getReleaseableBalance(v.address) == Wei(250000 * 2) * Wei(1e18)
    token.changeCliffTime(int(datetime.now().timestamp()) - (15 * 30 * 86400))
    assert token.getReleaseableBalance(v.address) == Wei(250000 * 3) * Wei(1e18)
    token.changeCliffTime(int(datetime.now().timestamp()) - (100 * 30 * 86400))
    assert token.getReleaseableBalance(v.address) == v.totalBalance - v.initialBalance
