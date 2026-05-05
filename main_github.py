from hashlib import sha256
import json
from datetime import datetime
from fastecdsa import ecdsa, curve


class Blockchain:
    """
    Educational proof-of-work blockchain prototype.

    This class demonstrates:
    - genesis block creation
    - transaction signature verification
    - basic proof-of-work mining
    - previous-hash block linkage

    This is not production blockchain software.
    """

    def __init__(self):
        self.chain = []
        self.pending_transaction = None
        self.create_genesis_block()

    def create_genesis_block(self):
        """
        Create the first block in the chain.
        """
        block = {
            "index": 1,
            "prev_hash": "0",
            "nonce": 234,
            "data": "This is the genesis block",
            "timestamp": self._current_timestamp(),
        }

        block["hash"] = self.hash_block(block)
        self.chain.append(block)

        return True

    def add_transaction(self, transaction, public_key, signature):
        """
        Verify a digitally signed transaction and store it as pending.

        Parameters:
        transaction: dict
            Transaction payload to be added to the next mined block.
        public_key:
            Public key used to verify the signature.
        signature:
            ECDSA signature for the transaction.
        """
        encoded_transaction = json.dumps(transaction, sort_keys=True).encode()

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
        """
        Mine a new block using a simple proof-of-work rule.

        The block hash must begin with a specified number of zeroes.
        """
        if self.pending_transaction is None:
            raise ValueError("No pending transaction to mine.")

        block = {
            "index": len(self.chain) + 1,
            "prev_hash": self.chain[-1]["hash"],
            "nonce": 234,
            "data": self.pending_transaction,
            "timestamp": self._current_timestamp(),
        }

        target_prefix = "0" * difficulty
        block_hash = self.hash_block(block)

        while not block_hash.startswith(target_prefix):
            block["nonce"] += 1
            block_hash = self.hash_block(block)

        block["hash"] = block_hash
        self.chain.append(block)

        self.pending_transaction = None

        return True

    @staticmethod
    def hash_block(block):
        """
        Create a SHA-256 hash of a block dictionary.
        """
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return sha256(encoded_block).hexdigest()

    @staticmethod
    def _current_timestamp():
        """
        Return a formatted timestamp.
        """
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")