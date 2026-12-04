from web3.module import (
    Module
)
from web3.method import (
    Method,
    default_root_munger,
)
from typing import (
    Callable,
    Awaitable,
    Any,
)
from web3.geth import GethAdmin, GethPersonal, GethTxPool
from web3.net import Net

class KlayApi(Module):
    namespace = "klay"
    
    
    _account_created: Method[Callable[..., Any]] = Method(
        namespace + "_" + "accountCreated".lstrip("$."), mungers=[default_root_munger]
    )

    def account_created(self, *args) -> Any:
        return self._account_created(*args)
    
    
    _accounts: Method[Callable[..., Any]] = Method(
        namespace + "_" + "accounts".lstrip("$."), mungers=[default_root_munger]
    )

    def accounts(self, *args) -> Any:
        return self._accounts(*args)
    
    
    _block_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "blockNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def block_number(self, *args) -> Any:
        return self._block_number(*args)
    
    
    _call: Method[Callable[..., Any]] = Method(
        namespace + "_" + "call".lstrip("$."), mungers=[default_root_munger]
    )

    def call(self, *args) -> Any:
        return self._call(*args)
    
    
    _chain_id: Method[Callable[..., Any]] = Method(
        namespace + "_" + "chainID".lstrip("$."), mungers=[default_root_munger]
    )

    def chain_id(self, *args) -> Any:
        return self._chain_id(*args)
    
    
    _client_version: Method[Callable[..., Any]] = Method(
        namespace + "_" + "clientVersion".lstrip("$."), mungers=[default_root_munger]
    )

    def client_version(self, *args) -> Any:
        return self._client_version(*args)
    
    
    _create_access_list: Method[Callable[..., Any]] = Method(
        namespace + "_" + "createAccessList".lstrip("$."), mungers=[default_root_munger]
    )

    def create_access_list(self, *args) -> Any:
        return self._create_access_list(*args)
    
    
    _decode_account_key: Method[Callable[..., Any]] = Method(
        namespace + "_" + "decodeAccountKey".lstrip("$."), mungers=[default_root_munger]
    )

    def decode_account_key(self, *args) -> Any:
        return self._decode_account_key(*args)
    
    
    _encode_account_key: Method[Callable[..., Any]] = Method(
        namespace + "_" + "encodeAccountKey".lstrip("$."), mungers=[default_root_munger]
    )

    def encode_account_key(self, *args) -> Any:
        return self._encode_account_key(*args)
    
    
    _estimate_computation_cost: Method[Callable[..., Any]] = Method(
        namespace + "_" + "estimateComputationCost".lstrip("$."), mungers=[default_root_munger]
    )

    def estimate_computation_cost(self, *args) -> Any:
        return self._estimate_computation_cost(*args)
    
    
    _estimate_gas: Method[Callable[..., Any]] = Method(
        namespace + "_" + "estimateGas".lstrip("$."), mungers=[default_root_munger]
    )

    def estimate_gas(self, *args) -> Any:
        return self._estimate_gas(*args)
    
    
    _fee_history: Method[Callable[..., Any]] = Method(
        namespace + "_" + "feeHistory".lstrip("$."), mungers=[default_root_munger]
    )

    def fee_history(self, *args) -> Any:
        return self._fee_history(*args)
    
    
    _fork_status: Method[Callable[..., Any]] = Method(
        namespace + "_" + "forkStatus".lstrip("$."), mungers=[default_root_munger]
    )

    def fork_status(self, *args) -> Any:
        return self._fork_status(*args)
    
    
    _gas_price: Method[Callable[..., Any]] = Method(
        namespace + "_" + "gasPrice".lstrip("$."), mungers=[default_root_munger]
    )

    def gas_price(self, *args) -> Any:
        return self._gas_price(*args)
    
    
    _get_account: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getAccount".lstrip("$."), mungers=[default_root_munger]
    )

    def get_account(self, *args) -> Any:
        return self._get_account(*args)
    
    
    _get_account_key: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getAccountKey".lstrip("$."), mungers=[default_root_munger]
    )

    def get_account_key(self, *args) -> Any:
        return self._get_account_key(*args)
    
    
    _get_active_address_from_registry: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getActiveAddressFromRegistry".lstrip("$."), mungers=[default_root_munger]
    )

    def get_active_address_from_registry(self, *args) -> Any:
        return self._get_active_address_from_registry(*args)
    
    
    _get_all_records_from_registry: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getAllRecordsFromRegistry".lstrip("$."), mungers=[default_root_munger]
    )

    def get_all_records_from_registry(self, *args) -> Any:
        return self._get_all_records_from_registry(*args)
    
    
    _get_balance: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBalance".lstrip("$."), mungers=[default_root_munger]
    )

    def get_balance(self, *args) -> Any:
        return self._get_balance(*args)
    
    
    _get_block_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_by_hash(self, *args) -> Any:
        return self._get_block_by_hash(*args)
    
    
    _get_block_by_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_by_number(self, *args) -> Any:
        return self._get_block_by_number(*args)
    
    
    _get_block_receipts: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockReceipts".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_receipts(self, *args) -> Any:
        return self._get_block_receipts(*args)
    
    
    _get_block_transaction_count_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockTransactionCountByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_transaction_count_by_hash(self, *args) -> Any:
        return self._get_block_transaction_count_by_hash(*args)
    
    
    _get_block_transaction_count_by_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockTransactionCountByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_transaction_count_by_number(self, *args) -> Any:
        return self._get_block_transaction_count_by_number(*args)
    
    
    _get_block_with_consensus_info_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockWithConsensusInfoByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_with_consensus_info_by_hash(self, *args) -> Any:
        return self._get_block_with_consensus_info_by_hash(*args)
    
    
    _get_block_with_consensus_info_by_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockWithConsensusInfoByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_with_consensus_info_by_number(self, *args) -> Any:
        return self._get_block_with_consensus_info_by_number(*args)
    
    
    _get_block_with_consensus_info_by_number_range: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockWithConsensusInfoByNumberRange".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_with_consensus_info_by_number_range(self, *args) -> Any:
        return self._get_block_with_consensus_info_by_number_range(*args)
    
    
    _get_bls_infos: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlsInfos".lstrip("$."), mungers=[default_root_munger]
    )

    def get_bls_infos(self, *args) -> Any:
        return self._get_bls_infos(*args)
    
    
    _get_chain_config: Method[Callable[..., Any]] = Method(
        namespace + "_" + "$getChainConfig".lstrip("$."), mungers=[default_root_munger]
    )

    def get_chain_config(self, *args) -> Any:
        return self._get_chain_config(*args)
    
    
    _get_code: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getCode".lstrip("$."), mungers=[default_root_munger]
    )

    def get_code(self, *args) -> Any:
        return self._get_code(*args)
    
    
    _get_committee: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getCommittee".lstrip("$."), mungers=[default_root_munger]
    )

    def get_committee(self, *args) -> Any:
        return self._get_committee(*args)
    
    
    _get_committee_size: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getCommitteeSize".lstrip("$."), mungers=[default_root_munger]
    )

    def get_committee_size(self, *args) -> Any:
        return self._get_committee_size(*args)
    
    
    _get_council: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getCouncil".lstrip("$."), mungers=[default_root_munger]
    )

    def get_council(self, *args) -> Any:
        return self._get_council(*args)
    
    
    _get_council_size: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getCouncilSize".lstrip("$."), mungers=[default_root_munger]
    )

    def get_council_size(self, *args) -> Any:
        return self._get_council_size(*args)
    
    
    _get_decoded_anchoring_transaction_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getDecodedAnchoringTransactionByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_decoded_anchoring_transaction_by_hash(self, *args) -> Any:
        return self._get_decoded_anchoring_transaction_by_hash(*args)
    
    
    _get_filter_changes: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getFilterChanges".lstrip("$."), mungers=[default_root_munger]
    )

    def get_filter_changes(self, *args) -> Any:
        return self._get_filter_changes(*args)
    
    
    _get_filter_logs: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getFilterLogs".lstrip("$."), mungers=[default_root_munger]
    )

    def get_filter_logs(self, *args) -> Any:
        return self._get_filter_logs(*args)
    
    
    _get_header_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getHeaderByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_header_by_hash(self, *args) -> Any:
        return self._get_header_by_hash(*args)
    
    
    _get_header_by_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getHeaderByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def get_header_by_number(self, *args) -> Any:
        return self._get_header_by_number(*args)
    
    
    _get_logs: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getLogs".lstrip("$."), mungers=[default_root_munger]
    )

    def get_logs(self, *args) -> Any:
        return self._get_logs(*args)
    
    
    _get_nodes_by_state: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getNodesByState".lstrip("$."), mungers=[default_root_munger]
    )

    def get_nodes_by_state(self, *args) -> Any:
        return self._get_nodes_by_state(*args)
    
    
    _get_params: Method[Callable[..., Any]] = Method(
        namespace + "_" + "$getParams".lstrip("$."), mungers=[default_root_munger]
    )

    def get_params(self, *args) -> Any:
        return self._get_params(*args)
    
    
    _get_proof: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getProof".lstrip("$."), mungers=[default_root_munger]
    )

    def get_proof(self, *args) -> Any:
        return self._get_proof(*args)
    
    
    _get_raw_transaction_by_block_hash_and_index: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getRawTransactionByBlockHashAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    def get_raw_transaction_by_block_hash_and_index(self, *args) -> Any:
        return self._get_raw_transaction_by_block_hash_and_index(*args)
    
    
    _get_raw_transaction_by_block_number_and_index: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getRawTransactionByBlockNumberAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    def get_raw_transaction_by_block_number_and_index(self, *args) -> Any:
        return self._get_raw_transaction_by_block_number_and_index(*args)
    
    
    _get_raw_transaction_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getRawTransactionByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_raw_transaction_by_hash(self, *args) -> Any:
        return self._get_raw_transaction_by_hash(*args)
    
    
    _get_rewards: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getRewards".lstrip("$."), mungers=[default_root_munger]
    )

    def get_rewards(self, *args) -> Any:
        return self._get_rewards(*args)
    
    
    _get_staking_info: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getStakingInfo".lstrip("$."), mungers=[default_root_munger]
    )

    def get_staking_info(self, *args) -> Any:
        return self._get_staking_info(*args)
    
    
    _get_storage_at: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getStorageAt".lstrip("$."), mungers=[default_root_munger]
    )

    def get_storage_at(self, *args) -> Any:
        return self._get_storage_at(*args)
    
    
    _get_total_supply: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTotalSupply".lstrip("$."), mungers=[default_root_munger]
    )

    def get_total_supply(self, *args) -> Any:
        return self._get_total_supply(*args)
    
    
    _get_transaction_by_block_hash_and_index: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTransactionByBlockHashAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    def get_transaction_by_block_hash_and_index(self, *args) -> Any:
        return self._get_transaction_by_block_hash_and_index(*args)
    
    
    _get_transaction_by_block_number_and_index: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTransactionByBlockNumberAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    def get_transaction_by_block_number_and_index(self, *args) -> Any:
        return self._get_transaction_by_block_number_and_index(*args)
    
    
    _get_transaction_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTransactionByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_transaction_by_hash(self, *args) -> Any:
        return self._get_transaction_by_hash(*args)
    
    
    _get_transaction_by_sender_tx_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTransactionBySenderTxHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_transaction_by_sender_tx_hash(self, *args) -> Any:
        return self._get_transaction_by_sender_tx_hash(*args)
    
    
    _get_transaction_count: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTransactionCount".lstrip("$."), mungers=[default_root_munger]
    )

    def get_transaction_count(self, *args) -> Any:
        return self._get_transaction_count(*args)
    
    
    _get_transaction_receipt: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTransactionReceipt".lstrip("$."), mungers=[default_root_munger]
    )

    def get_transaction_receipt(self, *args) -> Any:
        return self._get_transaction_receipt(*args)
    
    
    _get_transaction_receipt_by_sender_tx_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getTransactionReceiptBySenderTxHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_transaction_receipt_by_sender_tx_hash(self, *args) -> Any:
        return self._get_transaction_receipt_by_sender_tx_hash(*args)
    
    
    _is_console_log_enabled: Method[Callable[..., Any]] = Method(
        namespace + "_" + "isConsoleLogEnabled".lstrip("$."), mungers=[default_root_munger]
    )

    def is_console_log_enabled(self, *args) -> Any:
        return self._is_console_log_enabled(*args)
    
    
    _is_contract_account: Method[Callable[..., Any]] = Method(
        namespace + "_" + "isContractAccount".lstrip("$."), mungers=[default_root_munger]
    )

    def is_contract_account(self, *args) -> Any:
        return self._is_contract_account(*args)
    
    
    _is_parallel_db_write: Method[Callable[..., Any]] = Method(
        namespace + "_" + "isParallelDBWrite".lstrip("$."), mungers=[default_root_munger]
    )

    def is_parallel_db_write(self, *args) -> Any:
        return self._is_parallel_db_write(*args)
    
    
    _is_sender_tx_hash_indexing_enabled: Method[Callable[..., Any]] = Method(
        namespace + "_" + "isSenderTxHashIndexingEnabled".lstrip("$."), mungers=[default_root_munger]
    )

    def is_sender_tx_hash_indexing_enabled(self, *args) -> Any:
        return self._is_sender_tx_hash_indexing_enabled(*args)
    
    
    _lower_bound_gas_price: Method[Callable[..., Any]] = Method(
        namespace + "_" + "lowerBoundGasPrice".lstrip("$."), mungers=[default_root_munger]
    )

    def lower_bound_gas_price(self, *args) -> Any:
        return self._lower_bound_gas_price(*args)
    
    
    _max_priority_fee_per_gas: Method[Callable[..., Any]] = Method(
        namespace + "_" + "maxPriorityFeePerGas".lstrip("$."), mungers=[default_root_munger]
    )

    def max_priority_fee_per_gas(self, *args) -> Any:
        return self._max_priority_fee_per_gas(*args)
    
    
    _new_block_filter: Method[Callable[..., Any]] = Method(
        namespace + "_" + "newBlockFilter".lstrip("$."), mungers=[default_root_munger]
    )

    def new_block_filter(self, *args) -> Any:
        return self._new_block_filter(*args)
    
    
    _new_filter: Method[Callable[..., Any]] = Method(
        namespace + "_" + "newFilter".lstrip("$."), mungers=[default_root_munger]
    )

    def new_filter(self, *args) -> Any:
        return self._new_filter(*args)
    
    
    _new_pending_transaction_filter: Method[Callable[..., Any]] = Method(
        namespace + "_" + "newPendingTransactionFilter".lstrip("$."), mungers=[default_root_munger]
    )

    def new_pending_transaction_filter(self, *args) -> Any:
        return self._new_pending_transaction_filter(*args)
    
    
    _node_address: Method[Callable[..., Any]] = Method(
        namespace + "_" + "nodeAddress".lstrip("$."), mungers=[default_root_munger]
    )

    def node_address(self, *args) -> Any:
        return self._node_address(*args)
    
    
    _pending_transactions: Method[Callable[..., Any]] = Method(
        namespace + "_" + "pendingTransactions".lstrip("$."), mungers=[default_root_munger]
    )

    def pending_transactions(self, *args) -> Any:
        return self._pending_transactions(*args)
    
    
    _protocol_version: Method[Callable[..., Any]] = Method(
        namespace + "_" + "protocolVersion".lstrip("$."), mungers=[default_root_munger]
    )

    def protocol_version(self, *args) -> Any:
        return self._protocol_version(*args)
    
    
    _recover_from_message: Method[Callable[..., Any]] = Method(
        namespace + "_" + "recoverFromMessage".lstrip("$."), mungers=[default_root_munger]
    )

    def recover_from_message(self, *args) -> Any:
        return self._recover_from_message(*args)
    
    
    _recover_from_transaction: Method[Callable[..., Any]] = Method(
        namespace + "_" + "recoverFromTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    def recover_from_transaction(self, *args) -> Any:
        return self._recover_from_transaction(*args)
    
    
    _resend: Method[Callable[..., Any]] = Method(
        namespace + "_" + "resend".lstrip("$."), mungers=[default_root_munger]
    )

    def resend(self, *args) -> Any:
        return self._resend(*args)
    
    
    _rewardbase: Method[Callable[..., Any]] = Method(
        namespace + "_" + "rewardbase".lstrip("$."), mungers=[default_root_munger]
    )

    def rewardbase(self, *args) -> Any:
        return self._rewardbase(*args)
    
    
    _send_raw_transaction: Method[Callable[..., Any]] = Method(
        namespace + "_" + "sendRawTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    def send_raw_transaction(self, *args) -> Any:
        return self._send_raw_transaction(*args)
    
    
    _send_raw_transactions: Method[Callable[..., Any]] = Method(
        namespace + "_" + "sendRawTransactions".lstrip("$."), mungers=[default_root_munger]
    )

    def send_raw_transactions(self, *args) -> Any:
        return self._send_raw_transactions(*args)
    
    
    _send_transaction: Method[Callable[..., Any]] = Method(
        namespace + "_" + "sendTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    def send_transaction(self, *args) -> Any:
        return self._send_transaction(*args)
    
    
    _send_transaction_as_fee_payer: Method[Callable[..., Any]] = Method(
        namespace + "_" + "sendTransactionAsFeePayer".lstrip("$."), mungers=[default_root_munger]
    )

    def send_transaction_as_fee_payer(self, *args) -> Any:
        return self._send_transaction_as_fee_payer(*args)
    
    
    _sha3: Method[Callable[..., Any]] = Method(
        namespace + "_" + "sha3".lstrip("$."), mungers=[default_root_munger]
    )

    def sha3(self, *args) -> Any:
        return self._sha3(*args)
    
    
    _sign: Method[Callable[..., Any]] = Method(
        namespace + "_" + "sign".lstrip("$."), mungers=[default_root_munger]
    )

    def sign(self, *args) -> Any:
        return self._sign(*args)
    
    
    _sign_transaction: Method[Callable[..., Any]] = Method(
        namespace + "_" + "signTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    def sign_transaction(self, *args) -> Any:
        return self._sign_transaction(*args)
    
    
    _sign_transaction_as_fee_payer: Method[Callable[..., Any]] = Method(
        namespace + "_" + "signTransactionAsFeePayer".lstrip("$."), mungers=[default_root_munger]
    )

    def sign_transaction_as_fee_payer(self, *args) -> Any:
        return self._sign_transaction_as_fee_payer(*args)
    
    
    _subscribe: Method[Callable[..., Any]] = Method(
        namespace + "_" + "subscribe".lstrip("$."), mungers=[default_root_munger]
    )

    def subscribe(self, *args) -> Any:
        return self._subscribe(*args)
    
    
    _syncing: Method[Callable[..., Any]] = Method(
        namespace + "_" + "syncing".lstrip("$."), mungers=[default_root_munger]
    )

    def syncing(self, *args) -> Any:
        return self._syncing(*args)
    
    
    _uninstall_filter: Method[Callable[..., Any]] = Method(
        namespace + "_" + "uninstallFilter".lstrip("$."), mungers=[default_root_munger]
    )

    def uninstall_filter(self, *args) -> Any:
        return self._uninstall_filter(*args)
    
    
    _unsubscribe: Method[Callable[..., Any]] = Method(
        namespace + "_" + "unsubscribe".lstrip("$."), mungers=[default_root_munger]
    )

    def unsubscribe(self, *args) -> Any:
        return self._unsubscribe(*args)
    
    
    _upper_bound_gas_price: Method[Callable[..., Any]] = Method(
        namespace + "_" + "upperBoundGasPrice".lstrip("$."), mungers=[default_root_munger]
    )

    def upper_bound_gas_price(self, *args) -> Any:
        return self._upper_bound_gas_price(*args)
    

class AsyncKlayApi(Module):
    is_async = True
    namespace = "klay"
    
    
    _account_created: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "accountCreated".lstrip("$."), mungers=[default_root_munger]
    )

    async def account_created(self, *args) -> Any:
        return await self._account_created(*args)
    
    
    _accounts: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "accounts".lstrip("$."), mungers=[default_root_munger]
    )

    async def accounts(self, *args) -> Any:
        return await self._accounts(*args)
    
    
    _block_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "blockNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def block_number(self, *args) -> Any:
        return await self._block_number(*args)
    
    
    _call: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "call".lstrip("$."), mungers=[default_root_munger]
    )

    async def call(self, *args) -> Any:
        return await self._call(*args)
    
    
    _chain_id: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "chainID".lstrip("$."), mungers=[default_root_munger]
    )

    async def chain_id(self, *args) -> Any:
        return await self._chain_id(*args)
    
    
    _client_version: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "clientVersion".lstrip("$."), mungers=[default_root_munger]
    )

    async def client_version(self, *args) -> Any:
        return await self._client_version(*args)
    
    
    _create_access_list: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "createAccessList".lstrip("$."), mungers=[default_root_munger]
    )

    async def create_access_list(self, *args) -> Any:
        return await self._create_access_list(*args)
    
    
    _decode_account_key: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "decodeAccountKey".lstrip("$."), mungers=[default_root_munger]
    )

    async def decode_account_key(self, *args) -> Any:
        return await self._decode_account_key(*args)
    
    
    _encode_account_key: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "encodeAccountKey".lstrip("$."), mungers=[default_root_munger]
    )

    async def encode_account_key(self, *args) -> Any:
        return await self._encode_account_key(*args)
    
    
    _estimate_computation_cost: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "estimateComputationCost".lstrip("$."), mungers=[default_root_munger]
    )

    async def estimate_computation_cost(self, *args) -> Any:
        return await self._estimate_computation_cost(*args)
    
    
    _estimate_gas: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "estimateGas".lstrip("$."), mungers=[default_root_munger]
    )

    async def estimate_gas(self, *args) -> Any:
        return await self._estimate_gas(*args)
    
    
    _fee_history: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "feeHistory".lstrip("$."), mungers=[default_root_munger]
    )

    async def fee_history(self, *args) -> Any:
        return await self._fee_history(*args)
    
    
    _fork_status: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "forkStatus".lstrip("$."), mungers=[default_root_munger]
    )

    async def fork_status(self, *args) -> Any:
        return await self._fork_status(*args)
    
    
    _gas_price: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "gasPrice".lstrip("$."), mungers=[default_root_munger]
    )

    async def gas_price(self, *args) -> Any:
        return await self._gas_price(*args)
    
    
    _get_account: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getAccount".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_account(self, *args) -> Any:
        return await self._get_account(*args)
    
    
    _get_account_key: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getAccountKey".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_account_key(self, *args) -> Any:
        return await self._get_account_key(*args)
    
    
    _get_active_address_from_registry: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getActiveAddressFromRegistry".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_active_address_from_registry(self, *args) -> Any:
        return await self._get_active_address_from_registry(*args)
    
    
    _get_all_records_from_registry: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getAllRecordsFromRegistry".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_all_records_from_registry(self, *args) -> Any:
        return await self._get_all_records_from_registry(*args)
    
    
    _get_balance: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBalance".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_balance(self, *args) -> Any:
        return await self._get_balance(*args)
    
    
    _get_block_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_by_hash(self, *args) -> Any:
        return await self._get_block_by_hash(*args)
    
    
    _get_block_by_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_by_number(self, *args) -> Any:
        return await self._get_block_by_number(*args)
    
    
    _get_block_receipts: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockReceipts".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_receipts(self, *args) -> Any:
        return await self._get_block_receipts(*args)
    
    
    _get_block_transaction_count_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockTransactionCountByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_transaction_count_by_hash(self, *args) -> Any:
        return await self._get_block_transaction_count_by_hash(*args)
    
    
    _get_block_transaction_count_by_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockTransactionCountByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_transaction_count_by_number(self, *args) -> Any:
        return await self._get_block_transaction_count_by_number(*args)
    
    
    _get_block_with_consensus_info_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockWithConsensusInfoByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_with_consensus_info_by_hash(self, *args) -> Any:
        return await self._get_block_with_consensus_info_by_hash(*args)
    
    
    _get_block_with_consensus_info_by_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockWithConsensusInfoByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_with_consensus_info_by_number(self, *args) -> Any:
        return await self._get_block_with_consensus_info_by_number(*args)
    
    
    _get_block_with_consensus_info_by_number_range: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockWithConsensusInfoByNumberRange".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_with_consensus_info_by_number_range(self, *args) -> Any:
        return await self._get_block_with_consensus_info_by_number_range(*args)
    
    
    _get_bls_infos: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlsInfos".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_bls_infos(self, *args) -> Any:
        return await self._get_bls_infos(*args)
    
    
    _get_chain_config: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "$getChainConfig".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_chain_config(self, *args) -> Any:
        return await self._get_chain_config(*args)
    
    
    _get_code: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getCode".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_code(self, *args) -> Any:
        return await self._get_code(*args)
    
    
    _get_committee: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getCommittee".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_committee(self, *args) -> Any:
        return await self._get_committee(*args)
    
    
    _get_committee_size: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getCommitteeSize".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_committee_size(self, *args) -> Any:
        return await self._get_committee_size(*args)
    
    
    _get_council: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getCouncil".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_council(self, *args) -> Any:
        return await self._get_council(*args)
    
    
    _get_council_size: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getCouncilSize".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_council_size(self, *args) -> Any:
        return await self._get_council_size(*args)
    
    
    _get_decoded_anchoring_transaction_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getDecodedAnchoringTransactionByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_decoded_anchoring_transaction_by_hash(self, *args) -> Any:
        return await self._get_decoded_anchoring_transaction_by_hash(*args)
    
    
    _get_filter_changes: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getFilterChanges".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_filter_changes(self, *args) -> Any:
        return await self._get_filter_changes(*args)
    
    
    _get_filter_logs: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getFilterLogs".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_filter_logs(self, *args) -> Any:
        return await self._get_filter_logs(*args)
    
    
    _get_header_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getHeaderByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_header_by_hash(self, *args) -> Any:
        return await self._get_header_by_hash(*args)
    
    
    _get_header_by_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getHeaderByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_header_by_number(self, *args) -> Any:
        return await self._get_header_by_number(*args)
    
    
    _get_logs: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getLogs".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_logs(self, *args) -> Any:
        return await self._get_logs(*args)
    
    
    _get_nodes_by_state: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getNodesByState".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_nodes_by_state(self, *args) -> Any:
        return await self._get_nodes_by_state(*args)
    
    
    _get_params: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "$getParams".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_params(self, *args) -> Any:
        return await self._get_params(*args)
    
    
    _get_proof: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getProof".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_proof(self, *args) -> Any:
        return await self._get_proof(*args)
    
    
    _get_raw_transaction_by_block_hash_and_index: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getRawTransactionByBlockHashAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_raw_transaction_by_block_hash_and_index(self, *args) -> Any:
        return await self._get_raw_transaction_by_block_hash_and_index(*args)
    
    
    _get_raw_transaction_by_block_number_and_index: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getRawTransactionByBlockNumberAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_raw_transaction_by_block_number_and_index(self, *args) -> Any:
        return await self._get_raw_transaction_by_block_number_and_index(*args)
    
    
    _get_raw_transaction_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getRawTransactionByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_raw_transaction_by_hash(self, *args) -> Any:
        return await self._get_raw_transaction_by_hash(*args)
    
    
    _get_rewards: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getRewards".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_rewards(self, *args) -> Any:
        return await self._get_rewards(*args)
    
    
    _get_staking_info: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getStakingInfo".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_staking_info(self, *args) -> Any:
        return await self._get_staking_info(*args)
    
    
    _get_storage_at: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getStorageAt".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_storage_at(self, *args) -> Any:
        return await self._get_storage_at(*args)
    
    
    _get_total_supply: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTotalSupply".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_total_supply(self, *args) -> Any:
        return await self._get_total_supply(*args)
    
    
    _get_transaction_by_block_hash_and_index: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTransactionByBlockHashAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_transaction_by_block_hash_and_index(self, *args) -> Any:
        return await self._get_transaction_by_block_hash_and_index(*args)
    
    
    _get_transaction_by_block_number_and_index: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTransactionByBlockNumberAndIndex".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_transaction_by_block_number_and_index(self, *args) -> Any:
        return await self._get_transaction_by_block_number_and_index(*args)
    
    
    _get_transaction_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTransactionByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_transaction_by_hash(self, *args) -> Any:
        return await self._get_transaction_by_hash(*args)
    
    
    _get_transaction_by_sender_tx_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTransactionBySenderTxHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_transaction_by_sender_tx_hash(self, *args) -> Any:
        return await self._get_transaction_by_sender_tx_hash(*args)
    
    
    _get_transaction_count: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTransactionCount".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_transaction_count(self, *args) -> Any:
        return await self._get_transaction_count(*args)
    
    
    _get_transaction_receipt: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTransactionReceipt".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_transaction_receipt(self, *args) -> Any:
        return await self._get_transaction_receipt(*args)
    
    
    _get_transaction_receipt_by_sender_tx_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getTransactionReceiptBySenderTxHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_transaction_receipt_by_sender_tx_hash(self, *args) -> Any:
        return await self._get_transaction_receipt_by_sender_tx_hash(*args)
    
    
    _is_console_log_enabled: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "isConsoleLogEnabled".lstrip("$."), mungers=[default_root_munger]
    )

    async def is_console_log_enabled(self, *args) -> Any:
        return await self._is_console_log_enabled(*args)
    
    
    _is_contract_account: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "isContractAccount".lstrip("$."), mungers=[default_root_munger]
    )

    async def is_contract_account(self, *args) -> Any:
        return await self._is_contract_account(*args)
    
    
    _is_parallel_db_write: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "isParallelDBWrite".lstrip("$."), mungers=[default_root_munger]
    )

    async def is_parallel_db_write(self, *args) -> Any:
        return await self._is_parallel_db_write(*args)
    
    
    _is_sender_tx_hash_indexing_enabled: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "isSenderTxHashIndexingEnabled".lstrip("$."), mungers=[default_root_munger]
    )

    async def is_sender_tx_hash_indexing_enabled(self, *args) -> Any:
        return await self._is_sender_tx_hash_indexing_enabled(*args)
    
    
    _lower_bound_gas_price: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "lowerBoundGasPrice".lstrip("$."), mungers=[default_root_munger]
    )

    async def lower_bound_gas_price(self, *args) -> Any:
        return await self._lower_bound_gas_price(*args)
    
    
    _max_priority_fee_per_gas: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "maxPriorityFeePerGas".lstrip("$."), mungers=[default_root_munger]
    )

    async def max_priority_fee_per_gas(self, *args) -> Any:
        return await self._max_priority_fee_per_gas(*args)
    
    
    _new_block_filter: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "newBlockFilter".lstrip("$."), mungers=[default_root_munger]
    )

    async def new_block_filter(self, *args) -> Any:
        return await self._new_block_filter(*args)
    
    
    _new_filter: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "newFilter".lstrip("$."), mungers=[default_root_munger]
    )

    async def new_filter(self, *args) -> Any:
        return await self._new_filter(*args)
    
    
    _new_pending_transaction_filter: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "newPendingTransactionFilter".lstrip("$."), mungers=[default_root_munger]
    )

    async def new_pending_transaction_filter(self, *args) -> Any:
        return await self._new_pending_transaction_filter(*args)
    
    
    _node_address: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "nodeAddress".lstrip("$."), mungers=[default_root_munger]
    )

    async def node_address(self, *args) -> Any:
        return await self._node_address(*args)
    
    
    _pending_transactions: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "pendingTransactions".lstrip("$."), mungers=[default_root_munger]
    )

    async def pending_transactions(self, *args) -> Any:
        return await self._pending_transactions(*args)
    
    
    _protocol_version: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "protocolVersion".lstrip("$."), mungers=[default_root_munger]
    )

    async def protocol_version(self, *args) -> Any:
        return await self._protocol_version(*args)
    
    
    _recover_from_message: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "recoverFromMessage".lstrip("$."), mungers=[default_root_munger]
    )

    async def recover_from_message(self, *args) -> Any:
        return await self._recover_from_message(*args)
    
    
    _recover_from_transaction: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "recoverFromTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    async def recover_from_transaction(self, *args) -> Any:
        return await self._recover_from_transaction(*args)
    
    
    _resend: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "resend".lstrip("$."), mungers=[default_root_munger]
    )

    async def resend(self, *args) -> Any:
        return await self._resend(*args)
    
    
    _rewardbase: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "rewardbase".lstrip("$."), mungers=[default_root_munger]
    )

    async def rewardbase(self, *args) -> Any:
        return await self._rewardbase(*args)
    
    
    _send_raw_transaction: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "sendRawTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    async def send_raw_transaction(self, *args) -> Any:
        return await self._send_raw_transaction(*args)
    
    
    _send_raw_transactions: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "sendRawTransactions".lstrip("$."), mungers=[default_root_munger]
    )

    async def send_raw_transactions(self, *args) -> Any:
        return await self._send_raw_transactions(*args)
    
    
    _send_transaction: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "sendTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    async def send_transaction(self, *args) -> Any:
        return await self._send_transaction(*args)
    
    
    _send_transaction_as_fee_payer: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "sendTransactionAsFeePayer".lstrip("$."), mungers=[default_root_munger]
    )

    async def send_transaction_as_fee_payer(self, *args) -> Any:
        return await self._send_transaction_as_fee_payer(*args)
    
    
    _sha3: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "sha3".lstrip("$."), mungers=[default_root_munger]
    )

    async def sha3(self, *args) -> Any:
        return await self._sha3(*args)
    
    
    _sign: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "sign".lstrip("$."), mungers=[default_root_munger]
    )

    async def sign(self, *args) -> Any:
        return await self._sign(*args)
    
    
    _sign_transaction: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "signTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    async def sign_transaction(self, *args) -> Any:
        return await self._sign_transaction(*args)
    
    
    _sign_transaction_as_fee_payer: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "signTransactionAsFeePayer".lstrip("$."), mungers=[default_root_munger]
    )

    async def sign_transaction_as_fee_payer(self, *args) -> Any:
        return await self._sign_transaction_as_fee_payer(*args)
    
    
    _subscribe: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "subscribe".lstrip("$."), mungers=[default_root_munger]
    )

    async def subscribe(self, *args) -> Any:
        return await self._subscribe(*args)
    
    
    _syncing: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "syncing".lstrip("$."), mungers=[default_root_munger]
    )

    async def syncing(self, *args) -> Any:
        return await self._syncing(*args)
    
    
    _uninstall_filter: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "uninstallFilter".lstrip("$."), mungers=[default_root_munger]
    )

    async def uninstall_filter(self, *args) -> Any:
        return await self._uninstall_filter(*args)
    
    
    _unsubscribe: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "unsubscribe".lstrip("$."), mungers=[default_root_munger]
    )

    async def unsubscribe(self, *args) -> Any:
        return await self._unsubscribe(*args)
    
    
    _upper_bound_gas_price: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "upperBoundGasPrice".lstrip("$."), mungers=[default_root_munger]
    )

    async def upper_bound_gas_price(self, *args) -> Any:
        return await self._upper_bound_gas_price(*args)
    
