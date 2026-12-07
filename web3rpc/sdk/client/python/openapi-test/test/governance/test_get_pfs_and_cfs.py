import os
import re
from unittest import TestCase, skipUnless

from web3 import Web3
from web3py_ext import extend  # noqa: F401  (adds the governance namespace)

# governance_getPFS and governance_getCFS need a node with the governance
# namespace enabled; public endpoints do not expose it. Set GOVERNANCE_RPC to
# such a node (Kaia v3.0.0+) to run these tests. They are skipped otherwise.
GOVERNANCE_RPC = os.environ.get("GOVERNANCE_RPC")
ADDRESS = re.compile(r"^0x[0-9a-fA-F]{40}$")


@skipUnless(GOVERNANCE_RPC, "set GOVERNANCE_RPC to a node with the governance namespace")
class TestGetPFSAndCFS(TestCase):

    def setUp(self) -> None:
        self.w3 = Web3(Web3.HTTPProvider(GOVERNANCE_RPC))

    def assertScores(self, scores):
        for address, score in scores.items():
            self.assertRegex(address, ADDRESS)
            self.assertIsInstance(score, int)
            self.assertGreaterEqual(score, 0)

    def test_get_pfs(self):
        self.assertScores(self.w3.governance.get_pfs("latest"))

    def test_get_cfs(self):
        self.assertScores(self.w3.governance.get_cfs("latest"))
