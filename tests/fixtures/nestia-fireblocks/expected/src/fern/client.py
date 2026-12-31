

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .audit_logs.client import AsyncAuditLogsClient, AuditLogsClient
    from .blockchains_assets.client import AsyncBlockchainsAssetsClient, BlockchainsAssetsClient
    from .contracts.client import AsyncContractsClient, ContractsClient
    from .exchange_accounts.client import AsyncExchangeAccountsClient, ExchangeAccountsClient
    from .external_wallets.client import AsyncExternalWalletsClient, ExternalWalletsClient
    from .fiat_accounts.client import AsyncFiatAccountsClient, FiatAccountsClient
    from .gas_stations.client import AsyncGasStationsClient, GasStationsClient
    from .internal_wallets.client import AsyncInternalWalletsClient, InternalWalletsClient
    from .network_connections.client import AsyncNetworkConnectionsClient, NetworkConnectionsClient
    from .nf_ts_beta.client import AsyncNfTsBetaClient, NfTsBetaClient
    from .off_exchanges.client import AsyncOffExchangesClient, OffExchangesClient
    from .payments_cross_border_settlement.client import (
        AsyncPaymentsCrossBorderSettlementClient,
        PaymentsCrossBorderSettlementClient,
    )
    from .payments_payout.client import AsyncPaymentsPayoutClient, PaymentsPayoutClient
    from .policy_editor_beta.client import AsyncPolicyEditorBetaClient, PolicyEditorBetaClient
    from .transactions.client import AsyncTransactionsClient, TransactionsClient
    from .travel_rule_beta.client import AsyncTravelRuleBetaClient, TravelRuleBetaClient
    from .users.client import AsyncUsersClient, UsersClient
    from .vaults.client import AsyncVaultsClient, VaultsClient
    from .web3connections.client import AsyncWeb3ConnectionsClient, Web3ConnectionsClient
    from .webhooks.client import AsyncWebhooksClient, WebhooksClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    api_key : str
    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        api_key="YOUR_API_KEY",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            api_key=api_key,
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._vaults: typing.Optional[VaultsClient] = None
        self._exchange_accounts: typing.Optional[ExchangeAccountsClient] = None
        self._fiat_accounts: typing.Optional[FiatAccountsClient] = None
        self._network_connections: typing.Optional[NetworkConnectionsClient] = None
        self._internal_wallets: typing.Optional[InternalWalletsClient] = None
        self._external_wallets: typing.Optional[ExternalWalletsClient] = None
        self._contracts: typing.Optional[ContractsClient] = None
        self._blockchains_assets: typing.Optional[BlockchainsAssetsClient] = None
        self._transactions: typing.Optional[TransactionsClient] = None
        self._payments_cross_border_settlement: typing.Optional[PaymentsCrossBorderSettlementClient] = None
        self._payments_payout: typing.Optional[PaymentsPayoutClient] = None
        self._gas_stations: typing.Optional[GasStationsClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._audit_logs: typing.Optional[AuditLogsClient] = None
        self._off_exchanges: typing.Optional[OffExchangesClient] = None
        self._webhooks: typing.Optional[WebhooksClient] = None
        self._nf_ts_beta: typing.Optional[NfTsBetaClient] = None
        self._web3connections: typing.Optional[Web3ConnectionsClient] = None
        self._travel_rule_beta: typing.Optional[TravelRuleBetaClient] = None
        self._policy_editor_beta: typing.Optional[PolicyEditorBetaClient] = None

    @property
    def vaults(self):
        if self._vaults is None:
            from .vaults.client import VaultsClient

            self._vaults = VaultsClient(client_wrapper=self._client_wrapper)
        return self._vaults

    @property
    def exchange_accounts(self):
        if self._exchange_accounts is None:
            from .exchange_accounts.client import ExchangeAccountsClient

            self._exchange_accounts = ExchangeAccountsClient(client_wrapper=self._client_wrapper)
        return self._exchange_accounts

    @property
    def fiat_accounts(self):
        if self._fiat_accounts is None:
            from .fiat_accounts.client import FiatAccountsClient

            self._fiat_accounts = FiatAccountsClient(client_wrapper=self._client_wrapper)
        return self._fiat_accounts

    @property
    def network_connections(self):
        if self._network_connections is None:
            from .network_connections.client import NetworkConnectionsClient

            self._network_connections = NetworkConnectionsClient(client_wrapper=self._client_wrapper)
        return self._network_connections

    @property
    def internal_wallets(self):
        if self._internal_wallets is None:
            from .internal_wallets.client import InternalWalletsClient

            self._internal_wallets = InternalWalletsClient(client_wrapper=self._client_wrapper)
        return self._internal_wallets

    @property
    def external_wallets(self):
        if self._external_wallets is None:
            from .external_wallets.client import ExternalWalletsClient

            self._external_wallets = ExternalWalletsClient(client_wrapper=self._client_wrapper)
        return self._external_wallets

    @property
    def contracts(self):
        if self._contracts is None:
            from .contracts.client import ContractsClient

            self._contracts = ContractsClient(client_wrapper=self._client_wrapper)
        return self._contracts

    @property
    def blockchains_assets(self):
        if self._blockchains_assets is None:
            from .blockchains_assets.client import BlockchainsAssetsClient

            self._blockchains_assets = BlockchainsAssetsClient(client_wrapper=self._client_wrapper)
        return self._blockchains_assets

    @property
    def transactions(self):
        if self._transactions is None:
            from .transactions.client import TransactionsClient

            self._transactions = TransactionsClient(client_wrapper=self._client_wrapper)
        return self._transactions

    @property
    def payments_cross_border_settlement(self):
        if self._payments_cross_border_settlement is None:
            from .payments_cross_border_settlement.client import PaymentsCrossBorderSettlementClient

            self._payments_cross_border_settlement = PaymentsCrossBorderSettlementClient(
                client_wrapper=self._client_wrapper
            )
        return self._payments_cross_border_settlement

    @property
    def payments_payout(self):
        if self._payments_payout is None:
            from .payments_payout.client import PaymentsPayoutClient

            self._payments_payout = PaymentsPayoutClient(client_wrapper=self._client_wrapper)
        return self._payments_payout

    @property
    def gas_stations(self):
        if self._gas_stations is None:
            from .gas_stations.client import GasStationsClient

            self._gas_stations = GasStationsClient(client_wrapper=self._client_wrapper)
        return self._gas_stations

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def audit_logs(self):
        if self._audit_logs is None:
            from .audit_logs.client import AuditLogsClient

            self._audit_logs = AuditLogsClient(client_wrapper=self._client_wrapper)
        return self._audit_logs

    @property
    def off_exchanges(self):
        if self._off_exchanges is None:
            from .off_exchanges.client import OffExchangesClient

            self._off_exchanges = OffExchangesClient(client_wrapper=self._client_wrapper)
        return self._off_exchanges

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def nf_ts_beta(self):
        if self._nf_ts_beta is None:
            from .nf_ts_beta.client import NfTsBetaClient

            self._nf_ts_beta = NfTsBetaClient(client_wrapper=self._client_wrapper)
        return self._nf_ts_beta

    @property
    def web3connections(self):
        if self._web3connections is None:
            from .web3connections.client import Web3ConnectionsClient

            self._web3connections = Web3ConnectionsClient(client_wrapper=self._client_wrapper)
        return self._web3connections

    @property
    def travel_rule_beta(self):
        if self._travel_rule_beta is None:
            from .travel_rule_beta.client import TravelRuleBetaClient

            self._travel_rule_beta = TravelRuleBetaClient(client_wrapper=self._client_wrapper)
        return self._travel_rule_beta

    @property
    def policy_editor_beta(self):
        if self._policy_editor_beta is None:
            from .policy_editor_beta.client import PolicyEditorBetaClient

            self._policy_editor_beta = PolicyEditorBetaClient(client_wrapper=self._client_wrapper)
        return self._policy_editor_beta


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    api_key : str
    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        api_key="YOUR_API_KEY",
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            api_key=api_key,
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._vaults: typing.Optional[AsyncVaultsClient] = None
        self._exchange_accounts: typing.Optional[AsyncExchangeAccountsClient] = None
        self._fiat_accounts: typing.Optional[AsyncFiatAccountsClient] = None
        self._network_connections: typing.Optional[AsyncNetworkConnectionsClient] = None
        self._internal_wallets: typing.Optional[AsyncInternalWalletsClient] = None
        self._external_wallets: typing.Optional[AsyncExternalWalletsClient] = None
        self._contracts: typing.Optional[AsyncContractsClient] = None
        self._blockchains_assets: typing.Optional[AsyncBlockchainsAssetsClient] = None
        self._transactions: typing.Optional[AsyncTransactionsClient] = None
        self._payments_cross_border_settlement: typing.Optional[AsyncPaymentsCrossBorderSettlementClient] = None
        self._payments_payout: typing.Optional[AsyncPaymentsPayoutClient] = None
        self._gas_stations: typing.Optional[AsyncGasStationsClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._audit_logs: typing.Optional[AsyncAuditLogsClient] = None
        self._off_exchanges: typing.Optional[AsyncOffExchangesClient] = None
        self._webhooks: typing.Optional[AsyncWebhooksClient] = None
        self._nf_ts_beta: typing.Optional[AsyncNfTsBetaClient] = None
        self._web3connections: typing.Optional[AsyncWeb3ConnectionsClient] = None
        self._travel_rule_beta: typing.Optional[AsyncTravelRuleBetaClient] = None
        self._policy_editor_beta: typing.Optional[AsyncPolicyEditorBetaClient] = None

    @property
    def vaults(self):
        if self._vaults is None:
            from .vaults.client import AsyncVaultsClient

            self._vaults = AsyncVaultsClient(client_wrapper=self._client_wrapper)
        return self._vaults

    @property
    def exchange_accounts(self):
        if self._exchange_accounts is None:
            from .exchange_accounts.client import AsyncExchangeAccountsClient

            self._exchange_accounts = AsyncExchangeAccountsClient(client_wrapper=self._client_wrapper)
        return self._exchange_accounts

    @property
    def fiat_accounts(self):
        if self._fiat_accounts is None:
            from .fiat_accounts.client import AsyncFiatAccountsClient

            self._fiat_accounts = AsyncFiatAccountsClient(client_wrapper=self._client_wrapper)
        return self._fiat_accounts

    @property
    def network_connections(self):
        if self._network_connections is None:
            from .network_connections.client import AsyncNetworkConnectionsClient

            self._network_connections = AsyncNetworkConnectionsClient(client_wrapper=self._client_wrapper)
        return self._network_connections

    @property
    def internal_wallets(self):
        if self._internal_wallets is None:
            from .internal_wallets.client import AsyncInternalWalletsClient

            self._internal_wallets = AsyncInternalWalletsClient(client_wrapper=self._client_wrapper)
        return self._internal_wallets

    @property
    def external_wallets(self):
        if self._external_wallets is None:
            from .external_wallets.client import AsyncExternalWalletsClient

            self._external_wallets = AsyncExternalWalletsClient(client_wrapper=self._client_wrapper)
        return self._external_wallets

    @property
    def contracts(self):
        if self._contracts is None:
            from .contracts.client import AsyncContractsClient

            self._contracts = AsyncContractsClient(client_wrapper=self._client_wrapper)
        return self._contracts

    @property
    def blockchains_assets(self):
        if self._blockchains_assets is None:
            from .blockchains_assets.client import AsyncBlockchainsAssetsClient

            self._blockchains_assets = AsyncBlockchainsAssetsClient(client_wrapper=self._client_wrapper)
        return self._blockchains_assets

    @property
    def transactions(self):
        if self._transactions is None:
            from .transactions.client import AsyncTransactionsClient

            self._transactions = AsyncTransactionsClient(client_wrapper=self._client_wrapper)
        return self._transactions

    @property
    def payments_cross_border_settlement(self):
        if self._payments_cross_border_settlement is None:
            from .payments_cross_border_settlement.client import AsyncPaymentsCrossBorderSettlementClient

            self._payments_cross_border_settlement = AsyncPaymentsCrossBorderSettlementClient(
                client_wrapper=self._client_wrapper
            )
        return self._payments_cross_border_settlement

    @property
    def payments_payout(self):
        if self._payments_payout is None:
            from .payments_payout.client import AsyncPaymentsPayoutClient

            self._payments_payout = AsyncPaymentsPayoutClient(client_wrapper=self._client_wrapper)
        return self._payments_payout

    @property
    def gas_stations(self):
        if self._gas_stations is None:
            from .gas_stations.client import AsyncGasStationsClient

            self._gas_stations = AsyncGasStationsClient(client_wrapper=self._client_wrapper)
        return self._gas_stations

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def audit_logs(self):
        if self._audit_logs is None:
            from .audit_logs.client import AsyncAuditLogsClient

            self._audit_logs = AsyncAuditLogsClient(client_wrapper=self._client_wrapper)
        return self._audit_logs

    @property
    def off_exchanges(self):
        if self._off_exchanges is None:
            from .off_exchanges.client import AsyncOffExchangesClient

            self._off_exchanges = AsyncOffExchangesClient(client_wrapper=self._client_wrapper)
        return self._off_exchanges

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def nf_ts_beta(self):
        if self._nf_ts_beta is None:
            from .nf_ts_beta.client import AsyncNfTsBetaClient

            self._nf_ts_beta = AsyncNfTsBetaClient(client_wrapper=self._client_wrapper)
        return self._nf_ts_beta

    @property
    def web3connections(self):
        if self._web3connections is None:
            from .web3connections.client import AsyncWeb3ConnectionsClient

            self._web3connections = AsyncWeb3ConnectionsClient(client_wrapper=self._client_wrapper)
        return self._web3connections

    @property
    def travel_rule_beta(self):
        if self._travel_rule_beta is None:
            from .travel_rule_beta.client import AsyncTravelRuleBetaClient

            self._travel_rule_beta = AsyncTravelRuleBetaClient(client_wrapper=self._client_wrapper)
        return self._travel_rule_beta

    @property
    def policy_editor_beta(self):
        if self._policy_editor_beta is None:
            from .policy_editor_beta.client import AsyncPolicyEditorBetaClient

            self._policy_editor_beta = AsyncPolicyEditorBetaClient(client_wrapper=self._client_wrapper)
        return self._policy_editor_beta


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
