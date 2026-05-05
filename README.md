# Blockchain & Smart Contract Lab

Educational Python and Solidity lab exploring proof-of-work blockchain mechanics, transaction mining, smart contract state, mappings, and ERC-20 token fundamentals.

## Overview

This repository contains an educational blockchain and smart contract prototype developed as part of my CQF elective learning.

The project explores blockchain mechanics from first principles, including local block construction, transaction pooling, proof-of-work mining, nonce search, hash validation, and basic chain linkage. It also includes introductory Solidity smart contract examples covering state variables, mappings, constructors, `msg.sender`, token balances, and an ERC-20-style token using OpenZeppelin.

This is not a production blockchain, token launch, or deployable financial product. The purpose is to demonstrate implementation-level understanding of blockchain infrastructure and smart contract fundamentals.

## Project Components

The project is divided into two main parts:

1. A local prototype blockchain implemented in Python.
2. Introductory Solidity smart contracts developed and tested in Remix.

```text
blockchain-smart-contract-lab/
│
├── README.md
├── .gitignore
│
├── python_blockchain/
│   ├── main.py
│   ├── blockchain.py
│   └── transaction.py
│
├── solidity_contracts/
│   ├── Greeting.sol
│   ├── SimpleStorage.sol
│   ├── AddressAgeRegistry.sol
│   ├── MinimalToken.sol
│   └── ERC20Prototype.sol
│
├── screenshots/
│   ├── python_blockchain_output.png
│   ├── minimal_token_contract.png
│   └── erc20_prototype_contract.png
│
└── docs/
    └── learning_notes.md
