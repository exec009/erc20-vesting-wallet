from datetime import datetime
from brownie import Token, Wei, accounts, reverts

def transfer(token):
    token.transfer(accounts[1], supply/2)
    assert token.balanceOf(accounts[0]) == supply/2
    assert token.balanceOf(accounts[1]) == (supply/2)*0.995

def transferWhiteListed(token):
    token.transfer(accounts[1], supply/2)
    assert token.balanceOf(accounts[0]) == supply/2
    assert token.balanceOf(accounts[1]) == supply/2

def splitAmount(token, v1):
    token.transfer(accounts[1], v1/2)
    assert token.balanceOf(accounts[0]) == v1/2
    assert token.balanceOf(accounts[1]) == v1/2

def tokenSupplyTest(token):
    assert token.totalSupply() == supply

def cliffTimeChangeMonth(token, monthNumber):
    token.changeCliffTime(int(datetime.now().timestamp()) - (monthNumber * 86400 * 30))

def cliffTimeChangeTime(token, time):
    token.changeCliffTime(time)

def getTime():
    return int(datetime.now().timestamp())

def supplyTest(token, now, value):
    a = 0
    try:
        assert token.totalSupply() == value
    except:
        a = 1
    if(a == 1):
        assert token.test_totalSupply(now) == value

def deploy():
    return accounts[0].deploy(Token, supply)

def startCliff(token):
    return
    token.startCliff({'from': accounts[0]})


supply = Wei(100000000) * Wei(1e18)

class VestingAddress:
    def __init__(self, address, initialBalance, totalBalance, cliff, vestingDuration, amountPerMonth) -> None:
        self.address = address
        self.initialBalance = Wei(initialBalance) * Wei(1e18)
        self.totalBalance = Wei(totalBalance) * Wei(1e18)
        self.vesting = VestingPeriod(cliff, vestingDuration, amountPerMonth, initialBalance)
        assert round(amountPerMonth) == round((totalBalance - initialBalance) / vestingDuration), "amountPerMonth: " + str(amountPerMonth) + "\t" + str(round((totalBalance - initialBalance) / vestingDuration))

class VestingPeriod:
    def __init__(self, cliff, vestingDuration, amountPerMonth, initialBalance):
        self.cliff = cliff
        self.vestingDuration = vestingDuration
        self.amountPerMonth = amountPerMonth
        self.maxVestingBalance = self.amountPerMonth * vestingDuration
        self.maxBalance = self.maxVestingBalance + initialBalance
    def getReleaseableBalance(self, monthNumber):
        balance = 0 if self.cliff > 0 else self.amountPerMonth
        for x in range(min([monthNumber, self.vestingDuration + self.cliff])):
            month = x
            if (month >= self.cliff):
                balance += self.amountPerMonth
        return Wei(round(balance)) * Wei(1e18)
    def fiveSecondDiff(self):
        return (self.amountPerMonth/(86400 * 30)) * 10 * Wei(1e18)
    def isVestingStarted(self, monthNumber):
        return self.cliff < monthNumber


def toWei(amount):
    return Wei(amount) * Wei(1e18)

class Addresses:
    seed      = VestingAddress("0x1111aaaa1111aaaa1111aaaa1111aaaa1111aaaa", 1000000, 10000000, cliff=12, vestingDuration=36, amountPerMonth=250000)
    private   = VestingAddress("0x2222bbbb2222bbbb2222bbbb2222bbbb2222bbbb", 500000,  5000000,  cliff=6,  vestingDuration=30, amountPerMonth=150000)
    team      = VestingAddress("0x3333cccc3333cccc3333cccc3333cccc3333cccc", 0,       20000000, cliff=12, vestingDuration=36, amountPerMonth=555556)
    advisors  = VestingAddress("0x4444dddd4444dddd4444dddd4444dddd4444dddd", 0,       5000000,  cliff=12, vestingDuration=24, amountPerMonth=208333.333333)
    partners  = VestingAddress("0x5555eeee5555eeee5555eeee5555eeee5555eeee", 0,       7500000,  cliff=12, vestingDuration=12, amountPerMonth=625000)
    marketing = VestingAddress("0x6666ffff6666ffff6666ffff6666ffff6666ffff", 500000,  7500000,  cliff=0,  vestingDuration=36, amountPerMonth=194444)
    ecosystem = VestingAddress("0x7777000077770000777700007777000077770000", 0,       30000000, cliff=0,  vestingDuration=48, amountPerMonth=625000)
    liquidity = VestingAddress("0x8888111188881111888811118888111188881111", 1000000, 15000000, cliff=0,  vestingDuration=48, amountPerMonth=291667)
    All = {
        "seed": seed,
        "private": private,
        "team": team,
        "advisors": advisors,
        "partners": partners,
        "marketing": marketing,
        "ecosystem": ecosystem,
        "liquidity": liquidity
    }

def canChangeCliff(token):
    return hasattr(token, 'changeCliffTime')
