from block import Block

class Blockchain:
    def __init__(self):
        # Initialize the chain with a Genesis Block
        self.chain = [Block("01/01/2026", "Genesis Block", "0")]

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        # STUDENT TODO 2: Link the new block to the chain
        # Set the new_block's previous_hash to equal the hash of the latest block in the chain
        new_block.previous_hash = # FILL IN HERE
        
        # Recalculate the block's hash now that its previous_hash has changed
        new_block.hash = new_block.calculate_hash()
        
        # Add it to the list
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            # STUDENT TODO 3: Check if the chain link is broken
            # Write an IF statement: If the current block's previous_hash does NOT equal the previous block's hash, return False.
            
            # WRITE YOUR IF STATEMENT HERE

        # Chain is valid if the loop finishes without returning False
        return True
