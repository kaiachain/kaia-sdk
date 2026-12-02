package opensdk.sdk.apis.constant;

public class UrlConstants {

    private UrlConstants() {}

    // KAIROS_RPC is the name to use. BAOBAB_RPC (the testnet's old name) still works.
    public static final String KAIROS_RPC = System.getenv().getOrDefault("KAIROS_RPC", System.getenv().getOrDefault("BAOBAB_RPC", "https://public-en-kairos.node.kaia.io"));
    public static final String BAOBAB_RPC = KAIROS_RPC;

    public static final String RPC = System.getenv().getOrDefault("RPC", "https://public-en-kairos.node.kaia.io");

    public static final String CN_RPC = System.getenv().getOrDefault("CN_RPC", "https://public-node-api.klaytnapi.com/v1/cypress");

    public static final String GOVERNANCE_RPC= System.getenv().getOrDefault("GOVERNANCE_RPC", "https://public-en-kairos.node.kaia.io");

    public static final String PN_RPC = System.getenv().getOrDefault("PN_RPC", "http://172.16.1.223:8561");
    public static final String KEN_RPC="http://3.39.84.202:8651/";
}
