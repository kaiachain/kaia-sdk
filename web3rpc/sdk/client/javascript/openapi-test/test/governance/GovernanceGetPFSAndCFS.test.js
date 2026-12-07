const OpenSdk = require("opensdk-javascript");
const { expect } = require("@jest/globals");

// governance_getPFS and governance_getCFS need a node with the governance
// namespace enabled; public endpoints do not expose it. Set GOVERNANCE_RPC to
// such a node (Kaia v3.0.0+) to run these tests. They are skipped otherwise.
const GOVERNANCE_RPC = process.env.GOVERNANCE_RPC;
const maybe = GOVERNANCE_RPC ? describe : describe.skip;

const call = (fn, ...args) => new Promise((resolve, reject) => {
    fn(...args, (error, data) => (error ? reject(error) : resolve(data)));
});

function expectScores(scores) {
    expect(typeof scores).toBe("object");
    for (const [address, score] of Object.entries(scores)) {
        expect(address).toMatch(/^0x[0-9a-fA-F]{40}$/);
        expect(Number.isInteger(score)).toBe(true);
        expect(score).toBeGreaterThanOrEqual(0);
    }
}

maybe('governance_getPFS and governance_getCFS API', () => {
    const sdk = GOVERNANCE_RPC ? new OpenSdk(new OpenSdk.ApiClient(GOVERNANCE_RPC)) : null;

    test('should return proposal failure scores keyed by proposer', async () => {
        expectScores(await call(sdk.governance.getPFS.bind(sdk.governance), { blockNumberOrTag: "latest" }));
    });

    test('should return candidate failure scores keyed by candidate', async () => {
        expectScores(await call(sdk.governance.getCFS.bind(sdk.governance), { blockNumberOrTag: "latest" }));
    });
});
