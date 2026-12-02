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

class GovernanceApi(Module):
    namespace = "governance"
    
    
    _chain_config: Method[Callable[..., Any]] = Method(
        namespace + "_" + "chainConfig".lstrip("$."), mungers=[default_root_munger]
    )

    def chain_config(self, *args) -> Any:
        return self._chain_config(*args)
    
    
    _get_cfs: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getCFS".lstrip("$."), mungers=[default_root_munger]
    )

    def get_cfs(self, *args) -> Any:
        return self._get_cfs(*args)
    
    
    _get_chain_config: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getChainConfig".lstrip("$."), mungers=[default_root_munger]
    )

    def get_chain_config(self, *args) -> Any:
        return self._get_chain_config(*args)
    
    
    _get_params: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getParams".lstrip("$."), mungers=[default_root_munger]
    )

    def get_params(self, *args) -> Any:
        return self._get_params(*args)
    
    
    _get_pfs: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getPFS".lstrip("$."), mungers=[default_root_munger]
    )

    def get_pfs(self, *args) -> Any:
        return self._get_pfs(*args)
    
    
    _get_rewards_accumulated: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getRewardsAccumulated".lstrip("$."), mungers=[default_root_munger]
    )

    def get_rewards_accumulated(self, *args) -> Any:
        return self._get_rewards_accumulated(*args)
    
    
    _get_staking_info: Method[Callable[..., Any]] = Method(
        namespace + "_" + "getStakingInfo".lstrip("$."), mungers=[default_root_munger]
    )

    def get_staking_info(self, *args) -> Any:
        return self._get_staking_info(*args)
    
    
    _governance_status: Method[Callable[..., Any]] = Method(
        namespace + "_" + "governanceStatus".lstrip("$."), mungers=[default_root_munger]
    )

    def governance_status(self, *args) -> Any:
        return self._governance_status(*args)
    
    
    _idx_cache: Method[Callable[..., Any]] = Method(
        namespace + "_" + "idxCache".lstrip("$."), mungers=[default_root_munger]
    )

    def idx_cache(self, *args) -> Any:
        return self._idx_cache(*args)
    
    
    _idx_cache_from_db: Method[Callable[..., Any]] = Method(
        namespace + "_" + "idxCacheFromDb".lstrip("$."), mungers=[default_root_munger]
    )

    def idx_cache_from_db(self, *args) -> Any:
        return self._idx_cache_from_db(*args)
    
    
    _item_cache_from_db: Method[Callable[..., Any]] = Method(
        namespace + "_" + "itemCacheFromDb".lstrip("$."), mungers=[default_root_munger]
    )

    def item_cache_from_db(self, *args) -> Any:
        return self._item_cache_from_db(*args)
    
    
    _my_votes: Method[Callable[..., Any]] = Method(
        namespace + "_" + "myVotes".lstrip("$."), mungers=[default_root_munger]
    )

    def my_votes(self, *args) -> Any:
        return self._my_votes(*args)
    
    
    _my_voting_power: Method[Callable[..., Any]] = Method(
        namespace + "_" + "myVotingPower".lstrip("$."), mungers=[default_root_munger]
    )

    def my_voting_power(self, *args) -> Any:
        return self._my_voting_power(*args)
    
    
    _node_address: Method[Callable[..., Any]] = Method(
        namespace + "_" + "nodeAddress".lstrip("$."), mungers=[default_root_munger]
    )

    def node_address(self, *args) -> Any:
        return self._node_address(*args)
    
    
    _pending_changes: Method[Callable[..., Any]] = Method(
        namespace + "_" + "pendingChanges".lstrip("$."), mungers=[default_root_munger]
    )

    def pending_changes(self, *args) -> Any:
        return self._pending_changes(*args)
    
    
    _show_tally: Method[Callable[..., Any]] = Method(
        namespace + "_" + "showTally".lstrip("$."), mungers=[default_root_munger]
    )

    def show_tally(self, *args) -> Any:
        return self._show_tally(*args)
    
    
    _total_voting_power: Method[Callable[..., Any]] = Method(
        namespace + "_" + "totalVotingPower".lstrip("$."), mungers=[default_root_munger]
    )

    def total_voting_power(self, *args) -> Any:
        return self._total_voting_power(*args)
    
    
    _vote: Method[Callable[..., Any]] = Method(
        namespace + "_" + "vote".lstrip("$."), mungers=[default_root_munger]
    )

    def vote(self, *args) -> Any:
        return self._vote(*args)
    
    
    _votes: Method[Callable[..., Any]] = Method(
        namespace + "_" + "votes".lstrip("$."), mungers=[default_root_munger]
    )

    def votes(self, *args) -> Any:
        return self._votes(*args)
    

class AsyncGovernanceApi(Module):
    is_async = True
    namespace = "governance"
    
    
    _chain_config: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "chainConfig".lstrip("$."), mungers=[default_root_munger]
    )

    async def chain_config(self, *args) -> Any:
        return await self._chain_config(*args)
    
    
    _get_cfs: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getCFS".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_cfs(self, *args) -> Any:
        return await self._get_cfs(*args)
    
    
    _get_chain_config: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getChainConfig".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_chain_config(self, *args) -> Any:
        return await self._get_chain_config(*args)
    
    
    _get_params: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getParams".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_params(self, *args) -> Any:
        return await self._get_params(*args)
    
    
    _get_pfs: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getPFS".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_pfs(self, *args) -> Any:
        return await self._get_pfs(*args)
    
    
    _get_rewards_accumulated: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getRewardsAccumulated".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_rewards_accumulated(self, *args) -> Any:
        return await self._get_rewards_accumulated(*args)
    
    
    _get_staking_info: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "getStakingInfo".lstrip("$."), mungers=[default_root_munger]
    )

    async def get_staking_info(self, *args) -> Any:
        return await self._get_staking_info(*args)
    
    
    _governance_status: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "governanceStatus".lstrip("$."), mungers=[default_root_munger]
    )

    async def governance_status(self, *args) -> Any:
        return await self._governance_status(*args)
    
    
    _idx_cache: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "idxCache".lstrip("$."), mungers=[default_root_munger]
    )

    async def idx_cache(self, *args) -> Any:
        return await self._idx_cache(*args)
    
    
    _idx_cache_from_db: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "idxCacheFromDb".lstrip("$."), mungers=[default_root_munger]
    )

    async def idx_cache_from_db(self, *args) -> Any:
        return await self._idx_cache_from_db(*args)
    
    
    _item_cache_from_db: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "itemCacheFromDb".lstrip("$."), mungers=[default_root_munger]
    )

    async def item_cache_from_db(self, *args) -> Any:
        return await self._item_cache_from_db(*args)
    
    
    _my_votes: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "myVotes".lstrip("$."), mungers=[default_root_munger]
    )

    async def my_votes(self, *args) -> Any:
        return await self._my_votes(*args)
    
    
    _my_voting_power: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "myVotingPower".lstrip("$."), mungers=[default_root_munger]
    )

    async def my_voting_power(self, *args) -> Any:
        return await self._my_voting_power(*args)
    
    
    _node_address: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "nodeAddress".lstrip("$."), mungers=[default_root_munger]
    )

    async def node_address(self, *args) -> Any:
        return await self._node_address(*args)
    
    
    _pending_changes: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "pendingChanges".lstrip("$."), mungers=[default_root_munger]
    )

    async def pending_changes(self, *args) -> Any:
        return await self._pending_changes(*args)
    
    
    _show_tally: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "showTally".lstrip("$."), mungers=[default_root_munger]
    )

    async def show_tally(self, *args) -> Any:
        return await self._show_tally(*args)
    
    
    _total_voting_power: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "totalVotingPower".lstrip("$."), mungers=[default_root_munger]
    )

    async def total_voting_power(self, *args) -> Any:
        return await self._total_voting_power(*args)
    
    
    _vote: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "vote".lstrip("$."), mungers=[default_root_munger]
    )

    async def vote(self, *args) -> Any:
        return await self._vote(*args)
    
    
    _votes: Method[Callable[..., Awaitable[Any]]] = Method(
        namespace + "_" + "votes".lstrip("$."), mungers=[default_root_munger]
    )

    async def votes(self, *args) -> Any:
        return await self._votes(*args)
    
