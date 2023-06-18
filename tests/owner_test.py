import pytest
from brownie import Token, accounts, reverts
import shared

@pytest.fixture
def token():
    return shared.deploy()

def test_startCliff(token):
    return
    _pass = False
    try:
        token.startCliff({ 'from': accounts[2] })
    except:
        _pass = True
    assert _pass, "startCliff from non admin"

def test_startCliff1(token):
    return
    token.startCliff({ 'from': accounts[0] })
    assert True

def test_startCliff2(token):
    return
    token.transferOwnership(accounts[1], { 'from': accounts[0] })
    _pass = False
    try:
        token.startCliff({ 'from': accounts[0] })
    except:
        _pass = True
    assert _pass, "startCliff from non admin"
    token.startCliff({ 'from': accounts[1] })
