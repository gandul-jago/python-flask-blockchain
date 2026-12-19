import copy
import datetime
import hashlib
import json

from flask import Flask, jsonify, request


class Blockchain:
    def __init__(self, difficulty=4):
        self.chain = []
        self.difficulty = difficulty
        self.target = '0' * difficulty
        self.mine_block(data='hello World', previous_hash='0')

    def hash(self, block):
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    def get_previous_block(self):
        return self.chain[-1]

    def check_requirements(self, block, previous_block):
        if not block['data']:
            return False
        if block['timestamp'] < previous_block['timestamp']:
            return False
        if block['previous_hash'] != self.hash(previous_block):
            return False
        return True

    def mine_block(self, data, previous_hash=None):
        if previous_hash is None:
            previous_hash = self.hash(self.get_previous_block())

        block = {
            'index': len(self.chain) + 1,
            'nonce': 1,
            'timestamp': str(datetime.datetime.now()),
            'data': data,
            'previous_hash': previous_hash,
        }

        while not self.hash(block).startswith(self.target):
            block['nonce'] += 1

        if self.chain and not self.check_requirements(block, self.get_previous_block()):
            raise ValueError('Block ditolak: gagal check requirements')

        self.chain.append(block)
        return block

    def is_chain_valid(self):
        for i, block in enumerate(self.chain):
            if not self.hash(block).startswith(self.target):
                return False, block['index']
            if i > 0 and not self.check_requirements(block, self.chain[i - 1]):
                return False, block['index']
        return True, None


app = Flask(__name__)
blockchain = Blockchain(difficulty=4)
salinan_node_lain = copy.deepcopy(blockchain.chain)


@app.route('/chain', methods=['GET'])
def get_chain():
    chain = [dict(b, hash=blockchain.hash(b)) for b in blockchain.chain]
    return jsonify(length=len(chain), chain=chain)


@app.route('/mine', methods=['POST'])
def mine():
    global salinan_node_lain
    body = request.get_json(silent=True) or {}
    data = str(body.get('data', '')).strip()
    if not data:
        return jsonify(error='Data tidak boleh kosong'), 400
    block = blockchain.mine_block(data)
    salinan_node_lain = copy.deepcopy(blockchain.chain)
    return jsonify(message=f"Block #{block['index']} ditambahkan",
                   block=block, hash=blockchain.hash(block)), 201


@app.route('/validate', methods=['GET'])
def validate():
    valid, bermasalah = blockchain.is_chain_valid()
    return jsonify(valid=valid, block_bermasalah=bermasalah)


@app.route('/hack', methods=['POST'])
def hack():
    body = request.get_json(silent=True) or {}
    try:
        nomor = int(body.get('nomor', 0))
    except (TypeError, ValueError):
        nomor = 0
    if not 1 <= nomor <= len(blockchain.chain):
        return jsonify(error=f'Nomor block tidak valid (1-{len(blockchain.chain)})'), 400
    blockchain.chain[nomor - 1]['data'] = body.get('data') or 'DATA PALSU'
    return jsonify(message=f'Data block #{nomor} diubah, coba cek /validate')


@app.route('/restore', methods=['POST'])
def restore():
    blockchain.chain = copy.deepcopy(salinan_node_lain)
    return jsonify(message='Chain dipulihkan dari salinan node lain')

@app.route('/', methods=['GET'])
def index():
    return jsonify(
        message='Blockchain API',
        endpoints=['GET /chain', 'POST /mine', 'GET /validate', 'POST /hack', 'POST /restore']
    )


if __name__ == '__main__':
    app.run(debug=True)