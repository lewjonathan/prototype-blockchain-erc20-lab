from datetime import datetime
from hashlib import sha256
import json

from fastecdsa import curve, ecdsa


class Blockchain:
    def __init__(self):
        self.chain = []
        self.pending_transaction = None
        self.create_genesis_block()

    def create_genesis_block(self):
        block = {
            "index": 1,
            "previous_hash": "0",
            "nonce": 0,
            "data": "Genesis block",
            "timestamp": self.current_time(),
        }

        block["hash"] = self.hash_block(block)
        self.chain.append(block)

    def add_transaction(self, transaction, public_key, signature):
        encoded_transaction = self.encode(transaction)

        is_valid = ecdsa.verify(
            signature,
            encoded_transaction,
            public_key,
            curve.secp256k1,
            ecdsa.sha256,
        )

        if is_valid:
            self.pending_transaction = transaction
            return True

        return False

    def mine_block(self, difficulty=4):
        if self.pending_transaction is None:
            raise ValueError("No pending transaction to mine.")

        block = {
            "index": len(self.chain) + 1,
            "previous_hash": self.chain[-1]["hash"],
            "nonce": 0,
            "data": self.pending_transaction,
            "timestamp": self.current_time(),
        }

        block_hash = self.hash_block(block)
        target = "0" * difficulty

        while not block_hash.startswith(target):
            block["nonce"] += 1
            block_hash = self.hash_block(block)

        block["hash"] = block_hash
        self.chain.append(block)
        self.pending_transaction = None

        return block

    def is_valid_chain(self):
        for i in range(len(self.chain)):
            block = dict(self.chain[i])
            stored_hash = block.pop("hash")

            if stored_hash != self.hash_block(block):
                return False

            if i > 0:
                previous_block = self.chain[i - 1]
                if self.chain[i]["previous_hash"] != previous_block["hash"]:
                    return False

        return True

    @staticmethod
    def hash_block(block):
        encoded_block = Blockchain.encode(block)
        return sha256(encoded_block).hexdigest()

    @staticmethod
    def encode(data):
        return json.dumps(data, sort_keys=True).encode()

    @staticmethod
    def current_time():
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")