from web3 import Web3
from web3py_ext import extend

host = "https://public-en-kairos.node.kaia.io"

start_block = 1
end_block = 10  # inclusive; at most 50 blocks per call

w3 = Web3(Web3.HTTPProvider(host))
kaia_response = w3.kaia.get_block_with_consensus_info_by_number_range(start_block, end_block)

print(kaia_response)
