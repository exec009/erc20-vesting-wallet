from brownie import Wei, accounts, network, Token
from brownie.network import priority_fee

supply = Wei(100000000) * Wei(1e18)

def main():
    acct = accounts.load('deployer-account')
    Token.deploy(supply, {'from': acct, 'required_confs':1})
