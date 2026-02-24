import unittest
from block import Block
from blockchain import Blockchain

class TestBlockchain(unittest.TestCase):
    def setUp(self):
        self.my_coin = Blockchain()

    def test_calculate_hash_generates_valid_sha256(self):
        block = Block('01/01/2026', {'amount': 10})
        # A SHA256 hash should be exactly 64 characters long
        self.assertEqual(len(block.hash), 64)

    def test_is_chain_valid_returns_true_for_untampered_chain(self):
        self.my_coin.add_block(Block('02/01/2026', {'amount': 50}))
        self.my_coin.add_block(Block('03/01/2026', {'amount': 100}))
        
        self.assertTrue(self.my_coin.is_chain_valid())

    def test_is_chain_valid_returns_false_if_chain_links_are_broken(self):
        self.my_coin.add_block(Block('02/01/2026', {'amount': 50}))
        self.my_coin.add_block(Block('03/01/2026', {'amount': 100}))
        
        # Maliciously alter the data of block 1 (index 1)
        self.my_coin.chain[1].data = {'amount': 5000}
        
        # Maliciously recalculate the tampered block's hash to hide the data change
        self.my_coin.chain[1].hash = self.my_coin.chain[1].calculate_hash()
        
        # Even though block 1's hash matches its data now, block 2's previous_hash is broken
        self.assertFalse(self.my_coin.is_chain_valid())

if __name__ == '__main__':
    unittest.main()
