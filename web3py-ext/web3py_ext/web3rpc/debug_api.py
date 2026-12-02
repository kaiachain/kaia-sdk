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

class DebugApi(Module):
    namespace = "debug"
    
    
    _backtrace_at: Method[Callable[..., Any]] = Method(
        namespace + "_" + "backtraceAt".lstrip("$."), mungers=[default_root_munger]
    )

    def backtrace_at(self, *args) -> Any:
        return self._backtrace_at(*args)
    
    
    _block_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "blockProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def block_profile(self, *args) -> Any:
        return self._block_profile(*args)
    
    
    _chaindb_compact: Method[Callable[..., Any]] = Method(
        namespace + "_" + "chaindbCompact".lstrip("$."), mungers=[default_root_munger]
    )

    def chaindb_compact(self, *args) -> Any:
        return self._chaindb_compact(*args)
    
    
    _chaindb_property: Method[Callable[..., Any]] = Method(
        namespace + "_" + "chaindbProperty".lstrip("$."), mungers=[default_root_munger]
    )

    def chaindb_property(self, *args) -> Any:
        return self._chaindb_property(*args)
    
    
    _cpu_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "cpuProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def cpu_profile(self, *args) -> Any:
        return self._cpu_profile(*args)
    
    
    _dump_block: Method[Callable[..., Any]] = Method(
        namespace + "_" + "dumpBlock".lstrip("$."), mungers=[default_root_munger]
    )

    def dump_block(self, *args) -> Any:
        return self._dump_block(*args)
    
    
    _dump_state_trie: Method[Callable[..., Any]] = Method(
        namespace + "_" + "dumpStateTrie".lstrip("$."), mungers=[default_root_munger]
    )

    def dump_state_trie(self, *args) -> Any:
        return self._dump_state_trie(*args)
    
    
    _free_os_memory: Method[Callable[..., Any]] = Method(
        namespace + "_" + "freeOSMemory".lstrip("$."), mungers=[default_root_munger]
    )

    def free_os_memory(self, *args) -> Any:
        return self._free_os_memory(*args)
    
    
    _gasless_info: Method[Callable[..., Any]] = Method(
        namespace + "_" + "gaslessInfo".lstrip("$."), mungers=[default_root_munger]
    )

    def gasless_info(self, *args) -> Any:
        return self._gasless_info(*args)
    
    
    _gc_stats: Method[Callable[..., Any]] = Method(
        namespace + "_" + "gcStats".lstrip("$."), mungers=[default_root_munger]
    )

    def gc_stats(self, *args) -> Any:
        return self._gc_stats(*args)
    
    
    _get_bad_blocks: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBadBlocks".lstrip("$."), mungers=[default_root_munger]
    )

    def get_bad_blocks(self, *args) -> Any:
        return self._get_bad_blocks(*args)
    
    
    _get_block_rlp: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getBlockRlp".lstrip("$."), mungers=[default_root_munger]
    )

    def get_block_rlp(self, *args) -> Any:
        return self._get_block_rlp(*args)
    
    
    _get_modified_accounts_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getModifiedAccountsByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def get_modified_accounts_by_hash(self, *args) -> Any:
        return self._get_modified_accounts_by_hash(*args)
    
    
    _get_modified_accounts_by_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getModifiedAccountsByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def get_modified_accounts_by_number(self, *args) -> Any:
        return self._get_modified_accounts_by_number(*args)
    
    
    _get_modified_storage_nodes_by_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getModifiedStorageNodesByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def get_modified_storage_nodes_by_number(self, *args) -> Any:
        return self._get_modified_storage_nodes_by_number(*args)
    
    
    _go_trace: Method[Callable[..., Any]] = Method(
        namespace + "_" + "goTrace".lstrip("$."), mungers=[default_root_munger]
    )

    def go_trace(self, *args) -> Any:
        return self._go_trace(*args)
    
    
    _is_gasless_tx: Method[Callable[..., Any]] = Method(
        namespace + "_" + "isGaslessTx".lstrip("$."), mungers=[default_root_munger]
    )

    def is_gasless_tx(self, *args) -> Any:
        return self._is_gasless_tx(*args)
    
    
    _is_p_prof_running: Method[Callable[..., Any]] = Method(
        namespace + "_" + "isPProfRunning".lstrip("$."), mungers=[default_root_munger]
    )

    def is_p_prof_running(self, *args) -> Any:
        return self._is_p_prof_running(*args)
    
    
    _mem_stats: Method[Callable[..., Any]] = Method(
        namespace + "_" + "memStats".lstrip("$."), mungers=[default_root_munger]
    )

    def mem_stats(self, *args) -> Any:
        return self._mem_stats(*args)
    
    
    _metrics: Method[Callable[..., Any]] = Method(
        namespace + "_" + "metrics".lstrip("$."), mungers=[default_root_munger]
    )

    def metrics(self, *args) -> Any:
        return self._metrics(*args)
    
    
    _mutex_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "mutexProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def mutex_profile(self, *args) -> Any:
        return self._mutex_profile(*args)
    
    
    _preimage: Method[Callable[..., Any]] = Method(
        namespace + "_" + "preimage".lstrip("$."), mungers=[default_root_munger]
    )

    def preimage(self, *args) -> Any:
        return self._preimage(*args)
    
    
    _print_block: Method[Callable[..., Any]] = Method(
        namespace + "_" + "printBlock".lstrip("$."), mungers=[default_root_munger]
    )

    def print_block(self, *args) -> Any:
        return self._print_block(*args)
    
    
    _seed_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "seedHash".lstrip("$."), mungers=[default_root_munger]
    )

    def seed_hash(self, *args) -> Any:
        return self._seed_hash(*args)
    
    
    _set_block_profile_rate: Method[Callable[..., Any]] = Method(
        namespace + "_" + "setBlockProfileRate".lstrip("$."), mungers=[default_root_munger]
    )

    def set_block_profile_rate(self, *args) -> Any:
        return self._set_block_profile_rate(*args)
    
    
    _set_gc_percent: Method[Callable[..., Any]] = Method(
        namespace + "_" + "setGCPercent".lstrip("$."), mungers=[default_root_munger]
    )

    def set_gc_percent(self, *args) -> Any:
        return self._set_gc_percent(*args)
    
    
    _set_head: Method[Callable[..., Any]] = Method(
        namespace + "_" + "setHead".lstrip("$."), mungers=[default_root_munger]
    )

    def set_head(self, *args) -> Any:
        return self._set_head(*args)
    
    
    _set_mutex_profile_fraction: Method[Callable[..., Any]] = Method(
        namespace + "_" + "setMutexProfileFraction".lstrip("$."), mungers=[default_root_munger]
    )

    def set_mutex_profile_fraction(self, *args) -> Any:
        return self._set_mutex_profile_fraction(*args)
    
    
    _set_vm_log_target: Method[Callable[..., Any]] = Method(
        namespace + "_" + "setVMLogTarget".lstrip("$."), mungers=[default_root_munger]
    )

    def set_vm_log_target(self, *args) -> Any:
        return self._set_vm_log_target(*args)
    
    
    _stacks: Method[Callable[..., Any]] = Method(
        namespace + "_" + "stacks".lstrip("$."), mungers=[default_root_munger]
    )

    def stacks(self, *args) -> Any:
        return self._stacks(*args)
    
    
    _standard_trace_bad_block_to_file: Method[Callable[..., Any]] = Method(
        namespace + "_" + "standardTraceBadBlockToFile".lstrip("$."), mungers=[default_root_munger]
    )

    def standard_trace_bad_block_to_file(self, *args) -> Any:
        return self._standard_trace_bad_block_to_file(*args)
    
    
    _standard_trace_block_to_file: Method[Callable[..., Any]] = Method(
        namespace + "_" + "standardTraceBlockToFile".lstrip("$."), mungers=[default_root_munger]
    )

    def standard_trace_block_to_file(self, *args) -> Any:
        return self._standard_trace_block_to_file(*args)
    
    
    _start_collecting_trie_stats: Method[Callable[..., Any]] = Method(
        namespace + "_" + "startCollectingTrieStats".lstrip("$."), mungers=[default_root_munger]
    )

    def start_collecting_trie_stats(self, *args) -> Any:
        return self._start_collecting_trie_stats(*args)
    
    
    _start_contract_warm_up: Method[Callable[..., Any]] = Method(
        namespace + "_" + "startContractWarmUp".lstrip("$."), mungers=[default_root_munger]
    )

    def start_contract_warm_up(self, *args) -> Any:
        return self._start_contract_warm_up(*args)
    
    
    _start_cpu_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "startCPUProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def start_cpu_profile(self, *args) -> Any:
        return self._start_cpu_profile(*args)
    
    
    _start_go_trace: Method[Callable[..., Any]] = Method(
        namespace + "_" + "startGoTrace".lstrip("$."), mungers=[default_root_munger]
    )

    def start_go_trace(self, *args) -> Any:
        return self._start_go_trace(*args)
    
    
    _start_p_prof: Method[Callable[..., Any]] = Method(
        namespace + "_" + "startPProf".lstrip("$."), mungers=[default_root_munger]
    )

    def start_p_prof(self, *args) -> Any:
        return self._start_p_prof(*args)
    
    
    _start_warm_up: Method[Callable[..., Any]] = Method(
        namespace + "_" + "startWarmUp".lstrip("$."), mungers=[default_root_munger]
    )

    def start_warm_up(self, *args) -> Any:
        return self._start_warm_up(*args)
    
    
    _stop_cpu_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "stopCPUProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def stop_cpu_profile(self, *args) -> Any:
        return self._stop_cpu_profile(*args)
    
    
    _stop_go_trace: Method[Callable[..., Any]] = Method(
        namespace + "_" + "stopGoTrace".lstrip("$."), mungers=[default_root_munger]
    )

    def stop_go_trace(self, *args) -> Any:
        return self._stop_go_trace(*args)
    
    
    _stop_p_prof: Method[Callable[..., Any]] = Method(
        namespace + "_" + "stopPProf".lstrip("$."), mungers=[default_root_munger]
    )

    def stop_p_prof(self, *args) -> Any:
        return self._stop_p_prof(*args)
    
    
    _stop_warm_up: Method[Callable[..., Any]] = Method(
        namespace + "_" + "stopWarmUp".lstrip("$."), mungers=[default_root_munger]
    )

    def stop_warm_up(self, *args) -> Any:
        return self._stop_warm_up(*args)
    
    
    _storage_range_at: Method[Callable[..., Any]] = Method(
        namespace + "_" + "storageRangeAt".lstrip("$."), mungers=[default_root_munger]
    )

    def storage_range_at(self, *args) -> Any:
        return self._storage_range_at(*args)
    
    
    _trace_bad_block: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceBadBlock".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_bad_block(self, *args) -> Any:
        return self._trace_bad_block(*args)
    
    
    _trace_block: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceBlock".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_block(self, *args) -> Any:
        return self._trace_block(*args)
    
    
    _trace_block_by_hash: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceBlockByHash".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_block_by_hash(self, *args) -> Any:
        return self._trace_block_by_hash(*args)
    
    
    _trace_block_by_number: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceBlockByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_block_by_number(self, *args) -> Any:
        return self._trace_block_by_number(*args)
    
    
    _trace_block_by_number_range: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceBlockByNumberRange".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_block_by_number_range(self, *args) -> Any:
        return self._trace_block_by_number_range(*args)
    
    
    _trace_block_from_file: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceBlockFromFile".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_block_from_file(self, *args) -> Any:
        return self._trace_block_from_file(*args)
    
    
    _trace_call: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceCall".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_call(self, *args) -> Any:
        return self._trace_call(*args)
    
    
    _trace_chain: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceChain".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_chain(self, *args) -> Any:
        return self._trace_chain(*args)
    
    
    _trace_transaction: Method[Callable[..., Any]] = Method(
        namespace + "_" + "traceTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    def trace_transaction(self, *args) -> Any:
        return self._trace_transaction(*args)
    
    
    _verbosity: Method[Callable[..., Any]] = Method(
        namespace + "_" + "verbosity".lstrip("$."), mungers=[default_root_munger]
    )

    def verbosity(self, *args) -> Any:
        return self._verbosity(*args)
    
    
    _verbosity_by_id: Method[Callable[..., Any]] = Method(
        namespace + "_" + "verbosityByID".lstrip("$."), mungers=[default_root_munger]
    )

    def verbosity_by_id(self, *args) -> Any:
        return self._verbosity_by_id(*args)
    
    
    _verbosity_by_name: Method[Callable[..., Any]] = Method(
        namespace + "_" + "verbosityByName".lstrip("$."), mungers=[default_root_munger]
    )

    def verbosity_by_name(self, *args) -> Any:
        return self._verbosity_by_name(*args)
    
    
    _vmodule: Method[Callable[..., Any]] = Method(
        namespace + "_" + "vmodule".lstrip("$."), mungers=[default_root_munger]
    )

    def vmodule(self, *args) -> Any:
        return self._vmodule(*args)
    
    
    _write_block_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "writeBlockProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def write_block_profile(self, *args) -> Any:
        return self._write_block_profile(*args)
    
    
    _write_mem_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "writeMemProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def write_mem_profile(self, *args) -> Any:
        return self._write_mem_profile(*args)
    
    
    _write_mutex_profile: Method[Callable[..., Any]] = Method(
        namespace + "_" + "writeMutexProfile".lstrip("$."), mungers=[default_root_munger]
    )

    def write_mutex_profile(self, *args) -> Any:
        return self._write_mutex_profile(*args)
    

class AsyncDebugApi(Module):
    is_async = True
    namespace = "debug"
    
    
    _backtrace_at: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "backtraceAt".lstrip("$."), mungers=[default_root_munger]
    )

    async def backtrace_at(self, *args) -> Any:
        return await self._backtrace_at(*args)
    
    
    _block_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "blockProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def block_profile(self, *args) -> Any:
        return await self._block_profile(*args)
    
    
    _chaindb_compact: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "chaindbCompact".lstrip("$."), mungers=[default_root_munger]
    )

    async def chaindb_compact(self, *args) -> Any:
        return await self._chaindb_compact(*args)
    
    
    _chaindb_property: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "chaindbProperty".lstrip("$."), mungers=[default_root_munger]
    )

    async def chaindb_property(self, *args) -> Any:
        return await self._chaindb_property(*args)
    
    
    _cpu_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "cpuProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def cpu_profile(self, *args) -> Any:
        return await self._cpu_profile(*args)
    
    
    _dump_block: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "dumpBlock".lstrip("$."), mungers=[default_root_munger]
    )

    async def dump_block(self, *args) -> Any:
        return await self._dump_block(*args)
    
    
    _dump_state_trie: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "dumpStateTrie".lstrip("$."), mungers=[default_root_munger]
    )

    async def dump_state_trie(self, *args) -> Any:
        return await self._dump_state_trie(*args)
    
    
    _free_os_memory: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "freeOSMemory".lstrip("$."), mungers=[default_root_munger]
    )

    async def free_os_memory(self, *args) -> Any:
        return await self._free_os_memory(*args)
    
    
    _gasless_info: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "gaslessInfo".lstrip("$."), mungers=[default_root_munger]
    )

    async def gasless_info(self, *args) -> Any:
        return await self._gasless_info(*args)
    
    
    _gc_stats: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "gcStats".lstrip("$."), mungers=[default_root_munger]
    )

    async def gc_stats(self, *args) -> Any:
        return await self._gc_stats(*args)
    
    
    _get_bad_blocks: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBadBlocks".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_bad_blocks(self, *args) -> Any:
        return await self._get_bad_blocks(*args)
    
    
    _get_block_rlp: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getBlockRlp".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_block_rlp(self, *args) -> Any:
        return await self._get_block_rlp(*args)
    
    
    _get_modified_accounts_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getModifiedAccountsByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_modified_accounts_by_hash(self, *args) -> Any:
        return await self._get_modified_accounts_by_hash(*args)
    
    
    _get_modified_accounts_by_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getModifiedAccountsByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_modified_accounts_by_number(self, *args) -> Any:
        return await self._get_modified_accounts_by_number(*args)
    
    
    _get_modified_storage_nodes_by_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getModifiedStorageNodesByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_modified_storage_nodes_by_number(self, *args) -> Any:
        return await self._get_modified_storage_nodes_by_number(*args)
    
    
    _go_trace: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "goTrace".lstrip("$."), mungers=[default_root_munger]
    )

    async def go_trace(self, *args) -> Any:
        return await self._go_trace(*args)
    
    
    _is_gasless_tx: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "isGaslessTx".lstrip("$."), mungers=[default_root_munger]
    )

    async def is_gasless_tx(self, *args) -> Any:
        return await self._is_gasless_tx(*args)
    
    
    _is_p_prof_running: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "isPProfRunning".lstrip("$."), mungers=[default_root_munger]
    )

    async def is_p_prof_running(self, *args) -> Any:
        return await self._is_p_prof_running(*args)
    
    
    _mem_stats: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "memStats".lstrip("$."), mungers=[default_root_munger]
    )

    async def mem_stats(self, *args) -> Any:
        return await self._mem_stats(*args)
    
    
    _metrics: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "metrics".lstrip("$."), mungers=[default_root_munger]
    )

    async def metrics(self, *args) -> Any:
        return await self._metrics(*args)
    
    
    _mutex_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "mutexProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def mutex_profile(self, *args) -> Any:
        return await self._mutex_profile(*args)
    
    
    _preimage: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "preimage".lstrip("$."), mungers=[default_root_munger]
    )

    async def preimage(self, *args) -> Any:
        return await self._preimage(*args)
    
    
    _print_block: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "printBlock".lstrip("$."), mungers=[default_root_munger]
    )

    async def print_block(self, *args) -> Any:
        return await self._print_block(*args)
    
    
    _seed_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "seedHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def seed_hash(self, *args) -> Any:
        return await self._seed_hash(*args)
    
    
    _set_block_profile_rate: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "setBlockProfileRate".lstrip("$."), mungers=[default_root_munger]
    )

    async def set_block_profile_rate(self, *args) -> Any:
        return await self._set_block_profile_rate(*args)
    
    
    _set_gc_percent: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "setGCPercent".lstrip("$."), mungers=[default_root_munger]
    )

    async def set_gc_percent(self, *args) -> Any:
        return await self._set_gc_percent(*args)
    
    
    _set_head: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "setHead".lstrip("$."), mungers=[default_root_munger]
    )

    async def set_head(self, *args) -> Any:
        return await self._set_head(*args)
    
    
    _set_mutex_profile_fraction: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "setMutexProfileFraction".lstrip("$."), mungers=[default_root_munger]
    )

    async def set_mutex_profile_fraction(self, *args) -> Any:
        return await self._set_mutex_profile_fraction(*args)
    
    
    _set_vm_log_target: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "setVMLogTarget".lstrip("$."), mungers=[default_root_munger]
    )

    async def set_vm_log_target(self, *args) -> Any:
        return await self._set_vm_log_target(*args)
    
    
    _stacks: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "stacks".lstrip("$."), mungers=[default_root_munger]
    )

    async def stacks(self, *args) -> Any:
        return await self._stacks(*args)
    
    
    _standard_trace_bad_block_to_file: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "standardTraceBadBlockToFile".lstrip("$."), mungers=[default_root_munger]
    )

    async def standard_trace_bad_block_to_file(self, *args) -> Any:
        return await self._standard_trace_bad_block_to_file(*args)
    
    
    _standard_trace_block_to_file: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "standardTraceBlockToFile".lstrip("$."), mungers=[default_root_munger]
    )

    async def standard_trace_block_to_file(self, *args) -> Any:
        return await self._standard_trace_block_to_file(*args)
    
    
    _start_collecting_trie_stats: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "startCollectingTrieStats".lstrip("$."), mungers=[default_root_munger]
    )

    async def start_collecting_trie_stats(self, *args) -> Any:
        return await self._start_collecting_trie_stats(*args)
    
    
    _start_contract_warm_up: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "startContractWarmUp".lstrip("$."), mungers=[default_root_munger]
    )

    async def start_contract_warm_up(self, *args) -> Any:
        return await self._start_contract_warm_up(*args)
    
    
    _start_cpu_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "startCPUProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def start_cpu_profile(self, *args) -> Any:
        return await self._start_cpu_profile(*args)
    
    
    _start_go_trace: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "startGoTrace".lstrip("$."), mungers=[default_root_munger]
    )

    async def start_go_trace(self, *args) -> Any:
        return await self._start_go_trace(*args)
    
    
    _start_p_prof: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "startPProf".lstrip("$."), mungers=[default_root_munger]
    )

    async def start_p_prof(self, *args) -> Any:
        return await self._start_p_prof(*args)
    
    
    _start_warm_up: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "startWarmUp".lstrip("$."), mungers=[default_root_munger]
    )

    async def start_warm_up(self, *args) -> Any:
        return await self._start_warm_up(*args)
    
    
    _stop_cpu_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "stopCPUProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def stop_cpu_profile(self, *args) -> Any:
        return await self._stop_cpu_profile(*args)
    
    
    _stop_go_trace: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "stopGoTrace".lstrip("$."), mungers=[default_root_munger]
    )

    async def stop_go_trace(self, *args) -> Any:
        return await self._stop_go_trace(*args)
    
    
    _stop_p_prof: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "stopPProf".lstrip("$."), mungers=[default_root_munger]
    )

    async def stop_p_prof(self, *args) -> Any:
        return await self._stop_p_prof(*args)
    
    
    _stop_warm_up: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "stopWarmUp".lstrip("$."), mungers=[default_root_munger]
    )

    async def stop_warm_up(self, *args) -> Any:
        return await self._stop_warm_up(*args)
    
    
    _storage_range_at: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "storageRangeAt".lstrip("$."), mungers=[default_root_munger]
    )

    async def storage_range_at(self, *args) -> Any:
        return await self._storage_range_at(*args)
    
    
    _trace_bad_block: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceBadBlock".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_bad_block(self, *args) -> Any:
        return await self._trace_bad_block(*args)
    
    
    _trace_block: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceBlock".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_block(self, *args) -> Any:
        return await self._trace_block(*args)
    
    
    _trace_block_by_hash: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceBlockByHash".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_block_by_hash(self, *args) -> Any:
        return await self._trace_block_by_hash(*args)
    
    
    _trace_block_by_number: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceBlockByNumber".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_block_by_number(self, *args) -> Any:
        return await self._trace_block_by_number(*args)
    
    
    _trace_block_by_number_range: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceBlockByNumberRange".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_block_by_number_range(self, *args) -> Any:
        return await self._trace_block_by_number_range(*args)
    
    
    _trace_block_from_file: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceBlockFromFile".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_block_from_file(self, *args) -> Any:
        return await self._trace_block_from_file(*args)
    
    
    _trace_call: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceCall".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_call(self, *args) -> Any:
        return await self._trace_call(*args)
    
    
    _trace_chain: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceChain".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_chain(self, *args) -> Any:
        return await self._trace_chain(*args)
    
    
    _trace_transaction: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "traceTransaction".lstrip("$."), mungers=[default_root_munger]
    )

    async def trace_transaction(self, *args) -> Any:
        return await self._trace_transaction(*args)
    
    
    _verbosity: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "verbosity".lstrip("$."), mungers=[default_root_munger]
    )

    async def verbosity(self, *args) -> Any:
        return await self._verbosity(*args)
    
    
    _verbosity_by_id: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "verbosityByID".lstrip("$."), mungers=[default_root_munger]
    )

    async def verbosity_by_id(self, *args) -> Any:
        return await self._verbosity_by_id(*args)
    
    
    _verbosity_by_name: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "verbosityByName".lstrip("$."), mungers=[default_root_munger]
    )

    async def verbosity_by_name(self, *args) -> Any:
        return await self._verbosity_by_name(*args)
    
    
    _vmodule: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "vmodule".lstrip("$."), mungers=[default_root_munger]
    )

    async def vmodule(self, *args) -> Any:
        return await self._vmodule(*args)
    
    
    _write_block_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "writeBlockProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def write_block_profile(self, *args) -> Any:
        return await self._write_block_profile(*args)
    
    
    _write_mem_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "writeMemProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def write_mem_profile(self, *args) -> Any:
        return await self._write_mem_profile(*args)
    
    
    _write_mutex_profile: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "writeMutexProfile".lstrip("$."), mungers=[default_root_munger]
    )

    async def write_mutex_profile(self, *args) -> Any:
        return await self._write_mutex_profile(*args)
    
