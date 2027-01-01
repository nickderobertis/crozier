

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .bank_account.client import AsyncBankAccountClient, BankAccountClient
    from .currency.client import AsyncCurrencyClient, CurrencyClient
    from .document.client import AsyncDocumentClient, DocumentClient
    from .document_block.client import AsyncDocumentBlockClient, DocumentBlockClient
    from .document_export.client import AsyncDocumentExportClient, DocumentExportClient
    from .organization.client import AsyncOrganizationClient, OrganizationClient
    from .partner.client import AsyncPartnerClient, PartnerClient
    from .product.client import AsyncProductClient, ProductClient
    from .spending.client import AsyncSpendingClient, SpendingClient
    from .util.client import AsyncUtilClient, UtilClient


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
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._bank_account: typing.Optional[BankAccountClient] = None
        self._currency: typing.Optional[CurrencyClient] = None
        self._document_block: typing.Optional[DocumentBlockClient] = None
        self._document_export: typing.Optional[DocumentExportClient] = None
        self._document: typing.Optional[DocumentClient] = None
        self._organization: typing.Optional[OrganizationClient] = None
        self._partner: typing.Optional[PartnerClient] = None
        self._product: typing.Optional[ProductClient] = None
        self._spending: typing.Optional[SpendingClient] = None
        self._util: typing.Optional[UtilClient] = None

    @property
    def bank_account(self):
        if self._bank_account is None:
            from .bank_account.client import BankAccountClient

            self._bank_account = BankAccountClient(client_wrapper=self._client_wrapper)
        return self._bank_account

    @property
    def currency(self):
        if self._currency is None:
            from .currency.client import CurrencyClient

            self._currency = CurrencyClient(client_wrapper=self._client_wrapper)
        return self._currency

    @property
    def document_block(self):
        if self._document_block is None:
            from .document_block.client import DocumentBlockClient

            self._document_block = DocumentBlockClient(client_wrapper=self._client_wrapper)
        return self._document_block

    @property
    def document_export(self):
        if self._document_export is None:
            from .document_export.client import DocumentExportClient

            self._document_export = DocumentExportClient(client_wrapper=self._client_wrapper)
        return self._document_export

    @property
    def document(self):
        if self._document is None:
            from .document.client import DocumentClient

            self._document = DocumentClient(client_wrapper=self._client_wrapper)
        return self._document

    @property
    def organization(self):
        if self._organization is None:
            from .organization.client import OrganizationClient

            self._organization = OrganizationClient(client_wrapper=self._client_wrapper)
        return self._organization

    @property
    def partner(self):
        if self._partner is None:
            from .partner.client import PartnerClient

            self._partner = PartnerClient(client_wrapper=self._client_wrapper)
        return self._partner

    @property
    def product(self):
        if self._product is None:
            from .product.client import ProductClient

            self._product = ProductClient(client_wrapper=self._client_wrapper)
        return self._product

    @property
    def spending(self):
        if self._spending is None:
            from .spending.client import SpendingClient

            self._spending = SpendingClient(client_wrapper=self._client_wrapper)
        return self._spending

    @property
    def util(self):
        if self._util is None:
            from .util.client import UtilClient

            self._util = UtilClient(client_wrapper=self._client_wrapper)
        return self._util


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
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._bank_account: typing.Optional[AsyncBankAccountClient] = None
        self._currency: typing.Optional[AsyncCurrencyClient] = None
        self._document_block: typing.Optional[AsyncDocumentBlockClient] = None
        self._document_export: typing.Optional[AsyncDocumentExportClient] = None
        self._document: typing.Optional[AsyncDocumentClient] = None
        self._organization: typing.Optional[AsyncOrganizationClient] = None
        self._partner: typing.Optional[AsyncPartnerClient] = None
        self._product: typing.Optional[AsyncProductClient] = None
        self._spending: typing.Optional[AsyncSpendingClient] = None
        self._util: typing.Optional[AsyncUtilClient] = None

    @property
    def bank_account(self):
        if self._bank_account is None:
            from .bank_account.client import AsyncBankAccountClient

            self._bank_account = AsyncBankAccountClient(client_wrapper=self._client_wrapper)
        return self._bank_account

    @property
    def currency(self):
        if self._currency is None:
            from .currency.client import AsyncCurrencyClient

            self._currency = AsyncCurrencyClient(client_wrapper=self._client_wrapper)
        return self._currency

    @property
    def document_block(self):
        if self._document_block is None:
            from .document_block.client import AsyncDocumentBlockClient

            self._document_block = AsyncDocumentBlockClient(client_wrapper=self._client_wrapper)
        return self._document_block

    @property
    def document_export(self):
        if self._document_export is None:
            from .document_export.client import AsyncDocumentExportClient

            self._document_export = AsyncDocumentExportClient(client_wrapper=self._client_wrapper)
        return self._document_export

    @property
    def document(self):
        if self._document is None:
            from .document.client import AsyncDocumentClient

            self._document = AsyncDocumentClient(client_wrapper=self._client_wrapper)
        return self._document

    @property
    def organization(self):
        if self._organization is None:
            from .organization.client import AsyncOrganizationClient

            self._organization = AsyncOrganizationClient(client_wrapper=self._client_wrapper)
        return self._organization

    @property
    def partner(self):
        if self._partner is None:
            from .partner.client import AsyncPartnerClient

            self._partner = AsyncPartnerClient(client_wrapper=self._client_wrapper)
        return self._partner

    @property
    def product(self):
        if self._product is None:
            from .product.client import AsyncProductClient

            self._product = AsyncProductClient(client_wrapper=self._client_wrapper)
        return self._product

    @property
    def spending(self):
        if self._spending is None:
            from .spending.client import AsyncSpendingClient

            self._spending = AsyncSpendingClient(client_wrapper=self._client_wrapper)
        return self._spending

    @property
    def util(self):
        if self._util is None:
            from .util.client import AsyncUtilClient

            self._util = AsyncUtilClient(client_wrapper=self._client_wrapper)
        return self._util


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
