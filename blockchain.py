import hashlib
import time

blockchain = []

def create_genesis_block():
    return {
        "index": 0,
        "timestamp": time.time(),
        "data": "Genesis Block",
        "prev_hash": "0",
        "hash": ""
    }

def hash_block(block):
    block_str = f"{block['index']}{block['timestamp']}{block['data']}{block['prev_hash']}"
    return hashlib.sha256(block_str.encode()).hexdigest()

def add_block(data):
    prev_block = blockchain[-1] if blockchain else create_genesis_block()
    index = len(blockchain)
    block = {
        "index": index,
        "timestamp": time.time(),
        "data": data,
        "prev_hash": prev_block['hash'] if blockchain else "0"
    }
    block['hash'] = hash_block(block)
    blockchain.append(block)

def get_blockchain():
    return blockchain