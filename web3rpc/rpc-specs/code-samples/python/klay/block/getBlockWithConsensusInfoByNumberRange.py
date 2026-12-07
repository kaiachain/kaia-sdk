from web3 import Web3
from web3py_ext import extend

host = "https://public-en-kairos.node.kaia.io"

start_block = 1
end_block = 10  # inclusive; at most 50 blocks per call

w3 = Web3(Web3.HTTPProvider(host))
klay_response = w3.klay.get_block_with_consensus_info_by_number_range(start_block, end_block)

print(klay_response)
