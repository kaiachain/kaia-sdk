const OpenSdk = require("opensdk-javascript");
const { expect } = require("@jest/globals");

// tracerConfig and stateOverrides for debug_traceCall (Kaia v3.0.0). Public
// endpoints do not expose the debug namespace, so set DEBUG_RPC to a node that
// does, for example the Kairos archive node https://archive-en-kairos.node.kaia.io.
// The tests are skipped otherwise.
const DEBUG_RPC = process.env.DEBUG_RPC;
const maybe = DEBUG_RPC ? describe : describe.skip;

const call = (fn, ...args) => new Promise((resolve, reject) => {
    fn(...args, (error, data) => (error ? reject(error) : resolve(data)));
});

// Unused addresses: no balance and no code on chain, so every effect below
// comes from the state overrides.
const SENDER = "0x00000000000000000000000000000000000216c3";
const OUTER = "0x00000000000000000000000000000000000216a1";
const INNER = "0x00000000000000000000000000000000000216b2";
// Code that makes one plain CALL to INNER and stops.
const CALL_INNER_CODE = "0x60006000600060006000" + "73" + INNER.slice(2) + "5a" + "f1" + "00";
const ONE_KAIA = "0xde0b6b3a7640000";

maybe('debug_traceCall tracing options', () => {
    const sdk = DEBUG_RPC ? new OpenSdk(new OpenSdk.ApiClient(DEBUG_RPC)) : null;
    const traceCall = (callObject, options) =>
        call(sdk.debug.traceCall.bind(sdk.debug), callObject, "latest", options, {});

    test('stateOverrides should inject code before the call runs', async () => {
        const plain = await traceCall({ from: SENDER, to: OUTER }, { tracer: "fastCallTracer" });
        expect(plain.calls).toBeUndefined();

        const overridden = await traceCall({ from: SENDER, to: OUTER }, {
            tracer: "fastCallTracer",
            stateOverrides: { [OUTER]: { code: CALL_INNER_CODE } },
        });
        expect(overridden.calls).toHaveLength(1);
        expect(overridden.calls[0].to.toLowerCase()).toBe(INNER);
    });

    test('stateOverrides should set a balance before the call runs', async () => {
        const transfer = { from: SENDER, to: INNER, value: "0x1" };
        // The generated client passes JSON-RPC errors back as data.
        const failed = await traceCall(transfer, { tracer: "fastCallTracer" });
        expect(failed.message).toMatch(/insufficient balance/);

        const funded = await traceCall(transfer, {
            tracer: "fastCallTracer",
            stateOverrides: { [SENDER]: { balance: ONE_KAIA } },
        });
        expect(funded.type).toBe("CALL");
        expect(funded.error).toBeUndefined();
    });

    test.each(["fastCallTracer", "callTracer"])('tracerConfig.onlyTopCall should hide inner calls for %s', async (tracer) => {
        const result = await traceCall({ from: SENDER, to: OUTER }, {
            tracer,
            tracerConfig: { onlyTopCall: true },
            stateOverrides: { [OUTER]: { code: CALL_INNER_CODE } },
        });
        expect(result.to.toLowerCase()).toBe(OUTER);
        expect(result.calls).toBeUndefined();
    });

    test('tracerConfig.diffMode should return pre and post states for prestateTracer', async () => {
        const options = { tracer: "prestateTracer", stateOverrides: { [SENDER]: { balance: ONE_KAIA } } };
        const transfer = { from: SENDER, to: INNER, value: "0x1" };

        const flat = await traceCall(transfer, options);
        expect(flat).not.toHaveProperty("pre");
        expect(flat).toHaveProperty(SENDER);

        const diff = await traceCall(transfer, { ...options, tracerConfig: { diffMode: true } });
        expect(Object.keys(diff).sort()).toEqual(["post", "pre"]);
    });
});
