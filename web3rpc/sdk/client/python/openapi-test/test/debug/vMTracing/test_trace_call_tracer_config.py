import os
from unittest import TestCase, skipUnless

from web3 import Web3
from web3py_ext import extend  # noqa: F401  (adds the debug namespace)

# tracerConfig and stateOverrides for debug_traceCall (Kaia v3.0.0). Public
# endpoints do not expose the debug namespace, so set DEBUG_RPC to a node that
# does, for example the Kairos archive node https://archive-en-kairos.node.kaia.io.
# The tests are skipped otherwise.
DEBUG_RPC = os.environ.get("DEBUG_RPC")

# Unused addresses: no balance and no code on chain, so every effect below
# comes from the state overrides.
SENDER = "0x00000000000000000000000000000000000216c3"
OUTER = "0x00000000000000000000000000000000000216a1"
INNER = "0x00000000000000000000000000000000000216b2"
# Code that makes one plain CALL to INNER and stops.
CALL_INNER_CODE = "0x60006000600060006000" + "73" + INNER[2:] + "5a" + "f1" + "00"
ONE_KAIA = "0xde0b6b3a7640000"


@skipUnless(DEBUG_RPC, "set DEBUG_RPC to a node with the debug namespace")
class TestTraceCallTracerConfig(TestCase):

    def setUp(self) -> None:
        self.w3 = Web3(Web3.HTTPProvider(DEBUG_RPC))

    def trace_call(self, call, options):
        return self.w3.debug.trace_call(call, "latest", options)

    def test_state_overrides_inject_code(self):
        call = {"from": SENDER, "to": OUTER}
        plain = self.trace_call(call, {"tracer": "fastCallTracer"})
        self.assertNotIn("calls", plain)

        overridden = self.trace_call(
            call, {"tracer": "fastCallTracer", "stateOverrides": {OUTER: {"code": CALL_INNER_CODE}}}
        )
        self.assertEqual(len(overridden["calls"]), 1)
        self.assertEqual(overridden["calls"][0]["to"].lower(), INNER)

    def test_state_overrides_set_balance(self):
        transfer = {"from": SENDER, "to": INNER, "value": "0x1"}
        with self.assertRaisesRegex(ValueError, "insufficient balance"):
            self.trace_call(transfer, {"tracer": "fastCallTracer"})

        funded = self.trace_call(
            transfer, {"tracer": "fastCallTracer", "stateOverrides": {SENDER: {"balance": ONE_KAIA}}}
        )
        self.assertEqual(funded["type"], "CALL")
        self.assertNotIn("error", funded)

    def test_only_top_call_hides_inner_calls(self):
        for tracer in ("fastCallTracer", "callTracer"):
            with self.subTest(tracer=tracer):
                result = self.trace_call(
                    {"from": SENDER, "to": OUTER},
                    {
                        "tracer": tracer,
                        "tracerConfig": {"onlyTopCall": True},
                        "stateOverrides": {OUTER: {"code": CALL_INNER_CODE}},
                    },
                )
                self.assertEqual(result["to"].lower(), OUTER)
                self.assertNotIn("calls", result)

    def test_diff_mode_returns_pre_and_post(self):
        transfer = {"from": SENDER, "to": INNER, "value": "0x1"}
        options = {"tracer": "prestateTracer", "stateOverrides": {SENDER: {"balance": ONE_KAIA}}}

        flat = self.trace_call(transfer, options)
        self.assertNotIn("pre", flat)

        diff = self.trace_call(transfer, {**options, "tracerConfig": {"diffMode": True}})
        self.assertEqual(sorted(diff.keys()), ["post", "pre"])
