from web3 import Web3
from web3py_ext import extend

host = "https://public-en-kairos.node.kaia.io"

w3 = Web3(Web3.HTTPProvider(host))

# kaia_getNodesByState has no dedicated SDK wrapper; call it through the provider.
# Pass [] for the states filter to return nodes in all states (this argument is required).
kaia_response = w3.provider.make_request("kaia_getNodesByState", ["latest", ["ValActive"]])

print(kaia_response)
