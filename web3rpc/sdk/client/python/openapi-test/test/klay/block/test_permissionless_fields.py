import re
from unittest import TestCase

from web3 import Web3
from web3py_ext import extend  # noqa: F401  (adds the klay namespace)
from base.constants import KAIROS_URL

# Response fields added in Kaia v3.0.0 (Permissionless hardfork). These run
# against Kairos; mainnet returns them once it upgrades to v3.0.0.
HEX = re.compile(r"^0x[0-9a-fA-F]*$")


def as_hex(value):
    return value.hex() if isinstance(value, (bytes, bytearray)) else value


class TestKlayPermissionlessFields(TestCase):

    def setUp(self) -> None:
        self.w3 = Web3(Web3.HTTPProvider(KAIROS_URL))

    def test_header_has_vrank(self):
        header = self.w3.klay.get_header_by_number("latest")
        self.assertRegex(as_hex(header["vrank"]), HEX)

    def test_block_has_vrank(self):
        block = self.w3.klay.get_block_by_number("latest", False)
        self.assertRegex(as_hex(block["vrank"]), HEX)

    def test_block_with_consensus_info_has_vrank(self):
        block = self.w3.klay.get_block_with_consensus_info_by_number("latest")
        self.assertRegex(as_hex(block["vrank"]), HEX)

    def test_chain_config_has_permissionless_fields(self):
        config = self.w3.klay.get_chain_config("latest")
        self.assertIsInstance(config["permissionlessCompatibleBlock"], int)
        self.assertIsInstance(config["vrankEpoch"], int)
        self.assertGreater(config["vrankEpoch"], 0)

    def test_fee_history_has_blob_fields(self):
        block_count = 2
        history = self.w3.klay.fee_history(hex(block_count), "latest", [50])
        # Renamed from blobBaseFeePerGas in v3.0.0.
        self.assertNotIn("blobBaseFeePerGas", history)
        self.assertEqual(len(history["baseFeePerBlobGas"]), block_count + 1)
        self.assertEqual(len(history["blobGasUsedRatio"]), block_count)
        for ratio in history["blobGasUsedRatio"]:
            self.assertGreaterEqual(ratio, 0)
            self.assertLessEqual(ratio, 1)


class TestKlayV3BehaviourChanges(TestCase):

    def setUp(self) -> None:
        self.w3 = Web3(Web3.HTTPProvider(KAIROS_URL))

    def test_params_and_chain_config_reject_future_block(self):
        future = self.w3.eth.block_number + 100000
        with self.assertRaisesRegex(ValueError, "unknown block"):
            self.w3.klay.get_params(future)
        with self.assertRaisesRegex(ValueError, "unknown block"):
            self.w3.klay.get_chain_config(future)

    def test_consensus_info_range_allows_at_most_50_blocks(self):
        start = self.w3.eth.block_number - 200
        blocks = self.w3.klay.get_block_with_consensus_info_by_number_range(start, start + 49)
        self.assertEqual(len(blocks), 50)
        with self.assertRaisesRegex(ValueError, "should not exceed 50"):
            self.w3.klay.get_block_with_consensus_info_by_number_range(start, start + 50)

    def test_pending_tag_resolves_to_latest_block(self):
        before = self.w3.eth.block_number
        pending = self.w3.klay.get_block_by_number("pending", False)
        after = self.w3.eth.block_number
        number = int(pending["number"], 16) if isinstance(pending["number"], str) else pending["number"]
        # Before v3.0.0, an EN answered with an empty block one above the latest.
        self.assertGreaterEqual(number, before)
        self.assertLessEqual(number, after)
