import os

KLAYTN_URL = os.environ.get("RPC", "https://public-en-kairos.node.kaia.io")
# KAIROS_RPC is the name to use. BAOBAB_RPC (the testnet's old name) still works.
KAIROS_URL = os.environ.get("KAIROS_RPC") or os.environ.get("BAOBAB_RPC", 'https://public-en-kairos.node.kaia.io')
BAOBAB_URL = KAIROS_URL
GOVERNANCE_RPC = os.environ.get("GOVERNANCE_RPC",  "https://public-en-kairos.node.kaia.io")
PN_RPC = os.environ.get("PN_RPC", "http://172.16.1.223:8561")
