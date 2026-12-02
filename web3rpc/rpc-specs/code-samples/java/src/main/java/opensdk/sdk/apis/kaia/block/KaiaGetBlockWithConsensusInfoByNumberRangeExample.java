import org.web3j.protocol.kaia.core.method.response.KaiaGetBlockWithConsensusInfoByNumberRangeResponse;
import org.web3j.protocol.http.HttpService;
import org.web3j.protocol.kaia.Web3j;
import java.io.IOException;

public class KaiaGetBlockWithConsensusInfoByNumberRangeExample {
    private Web3j w3 = new Web3j(new HttpService("https://public-en-kairos.node.kaia.io"));
    void kaiaGetBlockWithConsensusInfoByNumberRangeExample() throws IOException {
        Integer startBlockNumber = 1;
        Integer endBlockNumber = 1; // inclusive; at most 50 blocks per call
        KaiaGetBlockWithConsensusInfoByNumberRangeResponse response = w3
            .kaiaGetBlockWithConsensusInfoByNumberRange(
                startBlockNumber,
                endBlockNumber)
            .send();
        response.getResult();
    }
}
