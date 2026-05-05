import json

from fastecdsa import curve, ecdsa, keys

from blockchain import Blockchain


def main():
    bc = Blockchain()

    private_key, public_key = keys.gen_keypair(curve.secp256k1)

    transaction = {
        "sender": "Alice",
        "recipient": "Bob",
        "amount": 25,
        "asset": "DEMO",
    }

    encoded_transaction = Blockchain.encode(transaction)

    signature = ecdsa.sign(
        encoded_transaction,
        private_key,
        curve=curve.secp256k1,
        hashfunc=ecdsa.sha256,
    )

    added = bc.add_transaction(transaction, public_key, signature)

    if not added:
        print("Transaction was rejected.")
        return

    print("Mining block...")
    mined_block = bc.mine_block(difficulty=4)

    print("\nMined block:")
    print(json.dumps(mined_block, indent=4))

    print("\nFull chain:")
    for block in bc.chain:
        print(json.dumps(block, indent=4))

    print("\nChain valid:", bc.is_valid_chain())


if __name__ == "__main__":
    main()