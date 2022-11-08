// contracts/Token.sol
// SPDX-License-Identifier: MIT
pragma solidity >=0.8.2 <0.9.0;

import "../node_modules/@openzeppelin/contracts/token/ERC20/ERC20.sol";
import "../node_modules/@openzeppelin/contracts/access/Ownable.sol";
import "./VestingWallet.sol";

contract Token is VestingWallet {
    constructor(uint256 initialSupply) VestingWallet("VaultToken", "VLT") {
        _mint(msg.sender, initialSupply);
        initiateVesting();
    }
}
