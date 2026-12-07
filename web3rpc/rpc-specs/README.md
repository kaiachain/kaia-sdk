# rpc-specs
## Directories
- JSON-RPC API definition in yaml based on [openapi 3.0](https://spec.openapis.org/oas/latest.html)
- paths
    - web3klaytn.yaml file in documentation refers to files created in the paths directory, and API definitions are grouped by the paths directory(tags).
- components
    - definition about requests, response, schemas
- code-samples
    - runnable examples with CURL, javascript, java and python
- namespaces
    - to store API specifictions that is used by the code generator (see generate-namespace.sh)

## operationId naming rules
Each method file sets an `operationId`. The code generators turn it into the
function name of the SDK clients, and the Python client also uses it as the
RPC method name it sends. OpenAPI expects it to be unique within one document,
and several namespaces are bundled into one document (`paths/all-except-eth`),
so methods with the same name in different namespaces can clash.

1. Use the method name without the namespace, spelled exactly as the node
   expects it, including capitals: `getBlockByNumber`, `getPFS`, `networkID`.
2. `kaia` namespace: put a `.` in front of every operationId (`.getParams`).
   The kaia methods are copies of the klay ones, so every name has a twin.
3. `klay` namespace: use the plain name. Only when the generated code clashes
   with another namespace, put a `$` in front. Today that is `$getChainConfig`
   and `$getParams` (both also exist in `governance`).
   One method outside `klay` needs it too: `$status` in `governance`, because
   `status` also exists in `txpool`. Do not rename it to `governanceStatus`.
   The generated clients would then call `governance_governanceStatus`, which
   the node does not have.
4. All other namespaces: plain name, no marker.
5. The markers are not part of the RPC name. The generated clients drop a
   leading `.` or `$`, so the node still receives `klay_getChainConfig`.

6. When a klay method has `$`, the klay and kaia files must use the same
   response schema: one shared `$ref`, not a copy under another name. The
   generator treats `.` and `$` alike, so `$getChainConfig` (klay) and
   `.getChainConfig` (kaia) get the same internal name and only work when
   their responses are identical. Example: `klay/configuration/getChainConfig.yaml`
   points at `KaiaGetChainConfigResp` in the kaia file. If the two differ, the
   Java generator refers to a class such as `KlayGetChainConfigResponse1`
   that it never writes, and the Java client no longer compiles.

### Adding a method whose name already exists in another namespace
1. Start with the plain name (or `.name` for kaia). Several shared names work
   without a marker, for example `getStakingInfo`, `nodeAddress`, `sign`,
   `sendTransaction`, `addPeer`.
2. Add the path to `paths/all-except-eth/index.yaml` as well. The JavaScript
   and Java generators read only that file.
3. Run `generate-namespace.sh`, then the JavaScript, Java and Python generate
   scripts under `web3rpc/sdk/client`.
4. A clash shows up as a generated name ending in a number
   (`GetChainConfigRequest1`, `KlayGetChainConfigResponse1`) or as a Java
   compile error. If that happens, add the marker from rule 3 and generate
   again.
5. Check that no existing function or class in the generated clients was
   renamed.

## Parameters are written twice
Each method lists its arguments under `parameters` (`in: query`) and again in
the `requestBody`. The code generators read `parameters` to build the function
arguments of the SDK clients. The request body is the real JSON-RPC payload.

The docs build (`documentation/scripts.js`) removes the `parameters` block, so
the API reference shows only the body. It finds the block with a pattern that
allows only these characters between `parameters:` and `requestBody:`: letters,
digits, spaces, and `. - _ : , " $ ' # / ( ) \ < >` and the backtick. A
parameter description with any other character, for example `[`, `]`, `;`,
`*` or `|`, keeps the block in the docs, and the page then shows query fields
that do not change the request body. After editing a parameter, bundle the
docs and check that no `in: query` is left in the output.
