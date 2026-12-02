const OpenSdk = require("opensdk-javascript");
const { expect } = require("@jest/globals");
const { KAIROS_RPC } = require("../../constant");

// Response fields added in Kaia v3.0.0 (Permissionless hardfork). These run
// against Kairos; mainnet returns them once it upgrades to v3.0.0.
const sdk = new OpenSdk(new OpenSdk.ApiClient(KAIROS_RPC));

const call = (fn, ...args) => new Promise((resolve, reject) => {
    fn(...args, (error, data) => (error ? reject(error) : resolve(data)));
});
const klay = (method) => sdk.klay[method].bind(sdk.klay);
const HEX = /^0x[0-9a-fA-F]*$/;

describe('Kaia v3.0.0 response fields (klay namespace)', () => {
    test('klay_getHeaderByNumber should return vrank', async () => {
        const header = await call(klay("getHeaderByNumber"), "latest", {});
        expect(header.vrank).toMatch(HEX);
    });

    test('klay_getBlockByNumber should return vrank', async () => {
        const block = await call(klay("getBlockByNumber"), "latest", false, {});
        expect(block.vrank).toMatch(HEX);
    });

    test('klay_getBlockWithConsensusInfoByNumber should return vrank', async () => {
        const block = await call(klay("getBlockWithConsensusInfoByNumber"), "latest", {});
        expect(block.vrank).toMatch(HEX);
    });

    test('klay_getChainConfig should return permissionlessCompatibleBlock and vrankEpoch', async () => {
        const config = await call(klay("getChainConfig"), { blockNumberOrTag: "latest" });
        expect(Number.isInteger(config.permissionlessCompatibleBlock)).toBe(true);
        expect(Number.isInteger(config.vrankEpoch)).toBe(true);
        expect(config.vrankEpoch).toBeGreaterThan(0);
    });

    test('klay_feeHistory should return baseFeePerBlobGas and blobGasUsedRatio', async () => {
        const blockCount = 2;
        const history = await call(klay("feeHistory"), "0x2", "latest", { rewardPercentiles: [50] });
        // Renamed from blobBaseFeePerGas in v3.0.0.
        expect(history).not.toHaveProperty("blobBaseFeePerGas");
        expect(history.baseFeePerBlobGas).toHaveLength(blockCount + 1);
        history.baseFeePerBlobGas.forEach((fee) => expect(fee).toMatch(HEX));
        expect(history.blobGasUsedRatio).toHaveLength(blockCount);
        history.blobGasUsedRatio.forEach((ratio) => {
            expect(ratio).toBeGreaterThanOrEqual(0);
            expect(ratio).toBeLessThanOrEqual(1);
        });
    });
});

describe('Kaia v3.0.0 behaviour changes (klay namespace)', () => {
    // The generated client passes JSON-RPC errors back as data.
    const expectRpcError = (result, pattern) => {
        expect(typeof result.code).toBe("number");
        expect(result.message).toMatch(pattern);
    };

    test('klay_getParams and klay_getChainConfig should reject a block above the latest block', async () => {
        const head = await call(klay("blockNumber"), {});
        const future = "0x" + (parseInt(head, 16) + 100000).toString(16);
        expectRpcError(await call(klay("getParams"), future, {}), /unknown block/);
        expectRpcError(await call(klay("getChainConfig"), { blockNumberOrTag: future }), /unknown block/);
    });

    test('klay_getBlockWithConsensusInfoByNumberRange should accept 50 blocks and reject 51', async () => {
        const start = parseInt(await call(klay("blockNumber"), {}), 16) - 200;
        const hex = (n) => "0x" + n.toString(16);
        const blocks = await call(klay("getBlockWithConsensusInfoByNumberRange"), hex(start), hex(start + 49), {});
        expect(Object.keys(blocks)).toHaveLength(50);
        expectRpcError(await call(klay("getBlockWithConsensusInfoByNumberRange"), hex(start), hex(start + 50), {}), /should not exceed 50/);
    });

    test('the pending block tag should resolve to the latest block', async () => {
        const before = parseInt(await call(klay("blockNumber"), {}), 16);
        const pending = await call(klay("getBlockByNumber"), "pending", false, {});
        const after = parseInt(await call(klay("blockNumber"), {}), 16);
        const number = parseInt(pending.number, 16);
        // Before v3.0.0, an EN answered with an empty block one above the latest.
        expect(number).toBeGreaterThanOrEqual(before);
        expect(number).toBeLessThanOrEqual(after);
    });
});
