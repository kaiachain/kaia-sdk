// Offline check of the generated @kaiachain/web3rpc package.
// Loads the built package and confirms every namespace is exported and
// has methods. Makes no network calls, so it is safe as a required check.
// Usage: node smoke-test.js [path-to-generated-package]
const path = require("path");

const pkgDir = path.resolve(process.argv[2] || path.join(__dirname, "openapi"));
const sdk = require(pkgDir);

const namespaces = [
  "AdminApi",
  "DebugApi",
  "GovernanceApi",
  "KaiaApi",
  "KlayApi",
  "MainbridgeApi",
  "NetApi",
  "PersonalApi",
  "SubbridgeApi",
  "TxpoolApi",
];

const errors = [];
if (typeof sdk.ApiClient !== "function") {
  errors.push("ApiClient is not exported");
}

for (const name of namespaces) {
  const Api = sdk[name];
  if (typeof Api !== "function") {
    errors.push(`${name} is not exported`);
    continue;
  }
  const methods = Object.getOwnPropertyNames(Api.prototype).filter(
    (m) => m !== "constructor" && typeof Api.prototype[m] === "function"
  );
  if (methods.length === 0) {
    errors.push(`${name} has no methods`);
    continue;
  }
  try {
    new Api(new sdk.ApiClient("http://localhost:8551"));
  } catch (e) {
    errors.push(`${name} cannot be constructed: ${e.message}`);
  }
  console.log(`ok ${name} (${methods.length} methods)`);
}

if (errors.length > 0) {
  console.error(errors.join("\n"));
  process.exit(1);
}
console.log(`ok ${require(path.join(pkgDir, "package.json")).name} loads`);
