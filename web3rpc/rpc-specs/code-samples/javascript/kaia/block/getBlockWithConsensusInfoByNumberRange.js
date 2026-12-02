const { JsonRpcProvider } = require("@kaiachain/ethers-ext");
(() => {
  const provider = new JsonRpcProvider("https://public-en-kairos.node.kaia.io");
  const startBlockNumber = 1;
  const endBlockNumber = 10; // inclusive; at most 50 blocks per call

  provider.kaia
    .getBlockWithConsensusInfoByNumberRange(
      startBlockNumber,
      endBlockNumber,
      {},
      (err, data, response) => {},
    )
    .then((data) => {
      console.log(data);
    });
})();
