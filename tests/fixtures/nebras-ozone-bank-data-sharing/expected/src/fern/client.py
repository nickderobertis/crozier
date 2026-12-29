

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .accounts.client import AccountsClient, AsyncAccountsClient
    from .balances.client import AsyncBalancesClient, BalancesClient
    from .beneficiaries.client import AsyncBeneficiariesClient, BeneficiariesClient
    from .customers.client import AsyncCustomersClient, CustomersClient
    from .direct_debits.client import AsyncDirectDebitsClient, DirectDebitsClient
    from .products.client import AsyncProductsClient, ProductsClient
    from .scheduled_payments.client import AsyncScheduledPaymentsClient, ScheduledPaymentsClient
    from .standing_orders.client import AsyncStandingOrdersClient, StandingOrdersClient
    from .statements.client import AsyncStatementsClient, StatementsClient
    from .transactions.client import AsyncTransactionsClient, TransactionsClient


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



    o3provider_id : str
    o3aspsp_id : str
    o3caller_org_id : str
    o3caller_client_id : str
    o3caller_software_statement_id : str
    o3api_uri : str
    o3api_operation : str
    o3consent_id : typing.Optional[str]
    o3caller_interaction_id : typing.Optional[str]
    o3ozone_interaction_id : str
    o3psu_identifier : typing.Optional[str]
    api_key : str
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
        o3provider_id="YOUR_O3PROVIDER_ID",
        o3aspsp_id="YOUR_O3ASPSP_ID",
        o3caller_org_id="YOUR_O3CALLER_ORG_ID",
        o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
        o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
        o3api_uri="YOUR_O3API_URI",
        o3api_operation="YOUR_O3API_OPERATION",
        o3consent_id="YOUR_O3CONSENT_ID",
        o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
        o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
        o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        o3provider_id: str,
        o3aspsp_id: str,
        o3caller_org_id: str,
        o3caller_client_id: str,
        o3caller_software_statement_id: str,
        o3api_uri: str,
        o3api_operation: str,
        o3consent_id: typing.Optional[str] = None,
        o3caller_interaction_id: typing.Optional[str] = None,
        o3ozone_interaction_id: str,
        o3psu_identifier: typing.Optional[str] = None,
        api_key: str,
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
            o3provider_id=o3provider_id,
            o3aspsp_id=o3aspsp_id,
            o3caller_org_id=o3caller_org_id,
            o3caller_client_id=o3caller_client_id,
            o3caller_software_statement_id=o3caller_software_statement_id,
            o3api_uri=o3api_uri,
            o3api_operation=o3api_operation,
            o3consent_id=o3consent_id,
            o3caller_interaction_id=o3caller_interaction_id,
            o3ozone_interaction_id=o3ozone_interaction_id,
            o3psu_identifier=o3psu_identifier,
            api_key=api_key,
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
        self._accounts: typing.Optional[AccountsClient] = None
        self._balances: typing.Optional[BalancesClient] = None
        self._transactions: typing.Optional[TransactionsClient] = None
        self._direct_debits: typing.Optional[DirectDebitsClient] = None
        self._scheduled_payments: typing.Optional[ScheduledPaymentsClient] = None
        self._standing_orders: typing.Optional[StandingOrdersClient] = None
        self._customers: typing.Optional[CustomersClient] = None
        self._beneficiaries: typing.Optional[BeneficiariesClient] = None
        self._products: typing.Optional[ProductsClient] = None
        self._statements: typing.Optional[StatementsClient] = None

    @property
    def accounts(self):
        if self._accounts is None:
            from .accounts.client import AccountsClient

            self._accounts = AccountsClient(client_wrapper=self._client_wrapper)
        return self._accounts

    @property
    def balances(self):
        if self._balances is None:
            from .balances.client import BalancesClient

            self._balances = BalancesClient(client_wrapper=self._client_wrapper)
        return self._balances

    @property
    def transactions(self):
        if self._transactions is None:
            from .transactions.client import TransactionsClient

            self._transactions = TransactionsClient(client_wrapper=self._client_wrapper)
        return self._transactions

    @property
    def direct_debits(self):
        if self._direct_debits is None:
            from .direct_debits.client import DirectDebitsClient

            self._direct_debits = DirectDebitsClient(client_wrapper=self._client_wrapper)
        return self._direct_debits

    @property
    def scheduled_payments(self):
        if self._scheduled_payments is None:
            from .scheduled_payments.client import ScheduledPaymentsClient

            self._scheduled_payments = ScheduledPaymentsClient(client_wrapper=self._client_wrapper)
        return self._scheduled_payments

    @property
    def standing_orders(self):
        if self._standing_orders is None:
            from .standing_orders.client import StandingOrdersClient

            self._standing_orders = StandingOrdersClient(client_wrapper=self._client_wrapper)
        return self._standing_orders

    @property
    def customers(self):
        if self._customers is None:
            from .customers.client import CustomersClient

            self._customers = CustomersClient(client_wrapper=self._client_wrapper)
        return self._customers

    @property
    def beneficiaries(self):
        if self._beneficiaries is None:
            from .beneficiaries.client import BeneficiariesClient

            self._beneficiaries = BeneficiariesClient(client_wrapper=self._client_wrapper)
        return self._beneficiaries

    @property
    def products(self):
        if self._products is None:
            from .products.client import ProductsClient

            self._products = ProductsClient(client_wrapper=self._client_wrapper)
        return self._products

    @property
    def statements(self):
        if self._statements is None:
            from .statements.client import StatementsClient

            self._statements = StatementsClient(client_wrapper=self._client_wrapper)
        return self._statements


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



    o3provider_id : str
    o3aspsp_id : str
    o3caller_org_id : str
    o3caller_client_id : str
    o3caller_software_statement_id : str
    o3api_uri : str
    o3api_operation : str
    o3consent_id : typing.Optional[str]
    o3caller_interaction_id : typing.Optional[str]
    o3ozone_interaction_id : str
    o3psu_identifier : typing.Optional[str]
    api_key : str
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

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        o3provider_id="YOUR_O3PROVIDER_ID",
        o3aspsp_id="YOUR_O3ASPSP_ID",
        o3caller_org_id="YOUR_O3CALLER_ORG_ID",
        o3caller_client_id="YOUR_O3CALLER_CLIENT_ID",
        o3caller_software_statement_id="YOUR_O3CALLER_SOFTWARE_STATEMENT_ID",
        o3api_uri="YOUR_O3API_URI",
        o3api_operation="YOUR_O3API_OPERATION",
        o3consent_id="YOUR_O3CONSENT_ID",
        o3caller_interaction_id="YOUR_O3CALLER_INTERACTION_ID",
        o3ozone_interaction_id="YOUR_O3OZONE_INTERACTION_ID",
        o3psu_identifier="YOUR_O3PSU_IDENTIFIER",
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        o3provider_id: str,
        o3aspsp_id: str,
        o3caller_org_id: str,
        o3caller_client_id: str,
        o3caller_software_statement_id: str,
        o3api_uri: str,
        o3api_operation: str,
        o3consent_id: typing.Optional[str] = None,
        o3caller_interaction_id: typing.Optional[str] = None,
        o3ozone_interaction_id: str,
        o3psu_identifier: typing.Optional[str] = None,
        api_key: str,
        headers: typing.Optional[typing.Dict[str, str]] = None,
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
            o3provider_id=o3provider_id,
            o3aspsp_id=o3aspsp_id,
            o3caller_org_id=o3caller_org_id,
            o3caller_client_id=o3caller_client_id,
            o3caller_software_statement_id=o3caller_software_statement_id,
            o3api_uri=o3api_uri,
            o3api_operation=o3api_operation,
            o3consent_id=o3consent_id,
            o3caller_interaction_id=o3caller_interaction_id,
            o3ozone_interaction_id=o3ozone_interaction_id,
            o3psu_identifier=o3psu_identifier,
            api_key=api_key,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._accounts: typing.Optional[AsyncAccountsClient] = None
        self._balances: typing.Optional[AsyncBalancesClient] = None
        self._transactions: typing.Optional[AsyncTransactionsClient] = None
        self._direct_debits: typing.Optional[AsyncDirectDebitsClient] = None
        self._scheduled_payments: typing.Optional[AsyncScheduledPaymentsClient] = None
        self._standing_orders: typing.Optional[AsyncStandingOrdersClient] = None
        self._customers: typing.Optional[AsyncCustomersClient] = None
        self._beneficiaries: typing.Optional[AsyncBeneficiariesClient] = None
        self._products: typing.Optional[AsyncProductsClient] = None
        self._statements: typing.Optional[AsyncStatementsClient] = None

    @property
    def accounts(self):
        if self._accounts is None:
            from .accounts.client import AsyncAccountsClient

            self._accounts = AsyncAccountsClient(client_wrapper=self._client_wrapper)
        return self._accounts

    @property
    def balances(self):
        if self._balances is None:
            from .balances.client import AsyncBalancesClient

            self._balances = AsyncBalancesClient(client_wrapper=self._client_wrapper)
        return self._balances

    @property
    def transactions(self):
        if self._transactions is None:
            from .transactions.client import AsyncTransactionsClient

            self._transactions = AsyncTransactionsClient(client_wrapper=self._client_wrapper)
        return self._transactions

    @property
    def direct_debits(self):
        if self._direct_debits is None:
            from .direct_debits.client import AsyncDirectDebitsClient

            self._direct_debits = AsyncDirectDebitsClient(client_wrapper=self._client_wrapper)
        return self._direct_debits

    @property
    def scheduled_payments(self):
        if self._scheduled_payments is None:
            from .scheduled_payments.client import AsyncScheduledPaymentsClient

            self._scheduled_payments = AsyncScheduledPaymentsClient(client_wrapper=self._client_wrapper)
        return self._scheduled_payments

    @property
    def standing_orders(self):
        if self._standing_orders is None:
            from .standing_orders.client import AsyncStandingOrdersClient

            self._standing_orders = AsyncStandingOrdersClient(client_wrapper=self._client_wrapper)
        return self._standing_orders

    @property
    def customers(self):
        if self._customers is None:
            from .customers.client import AsyncCustomersClient

            self._customers = AsyncCustomersClient(client_wrapper=self._client_wrapper)
        return self._customers

    @property
    def beneficiaries(self):
        if self._beneficiaries is None:
            from .beneficiaries.client import AsyncBeneficiariesClient

            self._beneficiaries = AsyncBeneficiariesClient(client_wrapper=self._client_wrapper)
        return self._beneficiaries

    @property
    def products(self):
        if self._products is None:
            from .products.client import AsyncProductsClient

            self._products = AsyncProductsClient(client_wrapper=self._client_wrapper)
        return self._products

    @property
    def statements(self):
        if self._statements is None:
            from .statements.client import AsyncStatementsClient

            self._statements = AsyncStatementsClient(client_wrapper=self._client_wrapper)
        return self._statements


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
