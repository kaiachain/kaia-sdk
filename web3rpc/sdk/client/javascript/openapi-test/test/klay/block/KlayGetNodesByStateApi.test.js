const OpenSdk = require("opensdk-javascript");
const { expect } = require("@jest/globals");
const { BAOBAB_RPC } = require("../../constant");

// klay_getNodesByState is only available after the Permissionless hardfork
// (Kaia v3.0.0). Kairos has it; mainnet gets it with the v3 upgrade.
const sdk = new OpenSdk(new OpenSdk.ApiClient(BAOBAB_RPC));

const STATES = ["Registered", "CandReady", "CandTesting", "ValInactive", "ValReady", "ValActive", "ValPaused", "ValExiting"];

// Wrap a callback-style SDK call in a promise so a test can make several calls.
// Pass every argument except the callback.
const call = (fn, ...args) => new Promise((resolve, reject) => {
    fn(...args, (error, data) => (error ? reject(error) : resolve(data)));
});
const klay = (method) => sdk.klay[method].bind(sdk.klay);

function expectNodeRecord(address, record) {
    expect(address).toMatch(/^0x[0-9a-fA-F]{40}$/);
    expect(STATES).toContain(record.state);
    expect(typeof record.stakingAmount).toBe("number");
    expect(typeof record.idleTimeout).toBe("string");
    expect(typeof record.pausedTimeout).toBe("string");
    expect(typeof record.suspended).toBe("boolean");
}

describe('klay_getNodesByState API', () => {
    test('should return only ValActive nodes when filtered by ValActive', async () => {
        const nodes = await call(klay("getNodesByState"), "latest", ["ValActive"], {});
        const entries = Object.entries(nodes);
        expect(entries.length).toBeGreaterThan(0);
        for (const [address, record] of entries) {
            expectNodeRecord(address, record);
            expect(record.state).toBe("ValActive");
        }
    });

    test('should return nodes in all states for an empty states array', async () => {
        const blockNumber = await call(klay("blockNumber"), {});
        const all = await call(klay("getNodesByState"), blockNumber, [], {});
        const active = await call(klay("getNodesByState"), blockNumber, ["ValActive"], {});
        for (const [address, record] of Object.entries(all)) expectNodeRecord(address, record);
        // Every ValActive node is also in the unfiltered result.
        for (const address of Object.keys(active)) expect(all).toHaveProperty(address);
    });

    test('should not return Registered nodes', async () => {
        // AddressBookV2 keeps Registered nodes out of the node list, so this filter is always empty.
        const nodes = await call(klay("getNodesByState"), "latest", ["Registered"], {});
        expect(nodes).toEqual({});
    });

    test('should require the states argument', () => {
        // The node rejects a call without states, so the spec marks it required
        // and the generated client refuses to send the request.
        expect(() => sdk.klay.getNodesByState("latest", undefined, {}, () => {})).toThrow(/states/);
    });

    test('should reject an unknown state', async () => {
        // The generated client passes JSON-RPC errors back as data.
        const result = await call(klay("getNodesByState"), "latest", ["NotAState"], {});
        expect(result.code).toBe(-32602);
        expect(result.message).toMatch(/invalid state string/);
    });

    test('council should be ValActive and ValPaused nodes; committee should be non-suspended ValActive nodes', async () => {
        const blockNumber = await call(klay("blockNumber"), {});
        const nodes = await call(klay("getNodesByState"), blockNumber, ["ValActive", "ValPaused"], {});
        const council = await call(klay("getCouncil"), { blockNumberOrTag: blockNumber });
        const committee = await call(klay("getCommittee"), { blockNumberOrTag: blockNumber });

        const lower = (list) => list.map((a) => a.toLowerCase()).sort();
        expect(lower(council)).toEqual(lower(Object.keys(nodes)));

        // KIP-286: if every ValActive node is suspended, the committee falls back to all ValActive nodes.
        const valActive = Object.entries(nodes).filter(([, r]) => r.state === "ValActive");
        const notSuspended = valActive.filter(([, r]) => !r.suspended);
        const eligible = new Set((notSuspended.length > 0 ? notSuspended : valActive).map(([a]) => a.toLowerCase()));
        for (const address of lower(committee)) expect(eligible.has(address)).toBe(true);
    });
});
