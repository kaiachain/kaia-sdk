import re
from unittest import TestCase

from web3 import Web3
from web3py_ext import extend  # noqa: F401  (adds the klay namespace)
from base.constants import BAOBAB_URL

# klay_getNodesByState is only available after the Permissionless hardfork
# (Kaia v3.0.0). Kairos has it; mainnet gets it with the v3 upgrade.
STATES = {"Registered", "CandReady", "CandTesting", "ValInactive", "ValReady", "ValActive", "ValPaused", "ValExiting"}
ADDRESS = re.compile(r"^0x[0-9a-fA-F]{40}$")


class TestKlayGetNodesByState(TestCase):

    def setUp(self) -> None:
        self.w3 = Web3(Web3.HTTPProvider(BAOBAB_URL))

    def assertNodeRecord(self, address, record):
        self.assertRegex(address, ADDRESS)
        self.assertIn(record["state"], STATES)
        self.assertIsInstance(record["stakingAmount"], int)
        self.assertIsInstance(record["idleTimeout"], str)
        self.assertIsInstance(record["pausedTimeout"], str)
        self.assertIsInstance(record["suspended"], bool)

    def test_post_filtered_by_state(self):
        nodes = self.w3.klay.get_nodes_by_state("latest", ["ValActive"])
        self.assertGreater(len(nodes), 0)
        for address, record in nodes.items():
            self.assertNodeRecord(address, record)
            self.assertEqual(record["state"], "ValActive")

    def test_post_empty_states_returns_all(self):
        block = self.w3.eth.block_number
        all_nodes = self.w3.klay.get_nodes_by_state(block, [])
        active = self.w3.klay.get_nodes_by_state(block, ["ValActive"])
        for address, record in all_nodes.items():
            self.assertNodeRecord(address, record)
        self.assertTrue(set(active).issubset(set(all_nodes)))

    def test_post_registered_nodes_not_returned(self):
        # AddressBookV2 keeps Registered nodes out of the node list, so this filter is always empty.
        self.assertEqual(dict(self.w3.klay.get_nodes_by_state("latest", ["Registered"])), {})

    def test_post_wrong_with_lack_paramaters(self):
        # states is required; the node rejects a call without it.
        with self.assertRaises(ValueError):
            self.w3.klay.get_nodes_by_state("latest")

    def test_post_wrong_with_unknown_state(self):
        with self.assertRaises(ValueError):
            self.w3.klay.get_nodes_by_state("latest", ["NotAState"])

    def test_council_and_committee_match_node_states(self):
        block = self.w3.eth.block_number
        nodes = self.w3.klay.get_nodes_by_state(block, ["ValActive", "ValPaused"])
        council = self.w3.klay.get_council(block)
        committee = self.w3.klay.get_committee(block)

        # Council: ValActive and ValPaused nodes.
        self.assertEqual(sorted(a.lower() for a in council), sorted(a.lower() for a in nodes))
        # Committee: ValActive nodes that are not suspended. KIP-286: if every
        # ValActive node is suspended, it falls back to all ValActive nodes.
        val_active = {a.lower() for a, r in nodes.items() if r["state"] == "ValActive"}
        not_suspended = {a.lower() for a, r in nodes.items() if r["state"] == "ValActive" and not r["suspended"]}
        self.assertTrue({a.lower() for a in committee}.issubset(not_suspended or val_active))
