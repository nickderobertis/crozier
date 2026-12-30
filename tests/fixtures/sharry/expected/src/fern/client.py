

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .account_management.client import AccountManagementClient, AsyncAccountManagementClient
    from .alias.client import AliasClient, AsyncAliasClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .information.client import AsyncInformationClient, InformationClient
    from .mail.client import AsyncMailClient, MailClient
    from .registration.client import AsyncRegistrationClient, RegistrationClient
    from .shares.client import AsyncSharesClient, SharesClient
    from .shares_public.client import AsyncSharesPublicClient, SharesPublicClient
    from .shares_upload.client import AsyncSharesUploadClient, SharesUploadClient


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



    sharry_alias : str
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
        sharry_alias="YOUR_SHARRY_ALIAS",
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        sharry_alias: str,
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
            sharry_alias=sharry_alias,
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
        self._information: typing.Optional[InformationClient] = None
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._registration: typing.Optional[RegistrationClient] = None
        self._account_management: typing.Optional[AccountManagementClient] = None
        self._alias: typing.Optional[AliasClient] = None
        self._shares_upload: typing.Optional[SharesUploadClient] = None
        self._shares: typing.Optional[SharesClient] = None
        self._shares_public: typing.Optional[SharesPublicClient] = None
        self._mail: typing.Optional[MailClient] = None

    @property
    def information(self):
        if self._information is None:
            from .information.client import InformationClient

            self._information = InformationClient(client_wrapper=self._client_wrapper)
        return self._information

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def registration(self):
        if self._registration is None:
            from .registration.client import RegistrationClient

            self._registration = RegistrationClient(client_wrapper=self._client_wrapper)
        return self._registration

    @property
    def account_management(self):
        if self._account_management is None:
            from .account_management.client import AccountManagementClient

            self._account_management = AccountManagementClient(client_wrapper=self._client_wrapper)
        return self._account_management

    @property
    def alias(self):
        if self._alias is None:
            from .alias.client import AliasClient

            self._alias = AliasClient(client_wrapper=self._client_wrapper)
        return self._alias

    @property
    def shares_upload(self):
        if self._shares_upload is None:
            from .shares_upload.client import SharesUploadClient

            self._shares_upload = SharesUploadClient(client_wrapper=self._client_wrapper)
        return self._shares_upload

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import SharesClient

            self._shares = SharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def shares_public(self):
        if self._shares_public is None:
            from .shares_public.client import SharesPublicClient

            self._shares_public = SharesPublicClient(client_wrapper=self._client_wrapper)
        return self._shares_public

    @property
    def mail(self):
        if self._mail is None:
            from .mail.client import MailClient

            self._mail = MailClient(client_wrapper=self._client_wrapper)
        return self._mail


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



    sharry_alias : str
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
        sharry_alias="YOUR_SHARRY_ALIAS",
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        sharry_alias: str,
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
            sharry_alias=sharry_alias,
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
        self._information: typing.Optional[AsyncInformationClient] = None
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._registration: typing.Optional[AsyncRegistrationClient] = None
        self._account_management: typing.Optional[AsyncAccountManagementClient] = None
        self._alias: typing.Optional[AsyncAliasClient] = None
        self._shares_upload: typing.Optional[AsyncSharesUploadClient] = None
        self._shares: typing.Optional[AsyncSharesClient] = None
        self._shares_public: typing.Optional[AsyncSharesPublicClient] = None
        self._mail: typing.Optional[AsyncMailClient] = None

    @property
    def information(self):
        if self._information is None:
            from .information.client import AsyncInformationClient

            self._information = AsyncInformationClient(client_wrapper=self._client_wrapper)
        return self._information

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def registration(self):
        if self._registration is None:
            from .registration.client import AsyncRegistrationClient

            self._registration = AsyncRegistrationClient(client_wrapper=self._client_wrapper)
        return self._registration

    @property
    def account_management(self):
        if self._account_management is None:
            from .account_management.client import AsyncAccountManagementClient

            self._account_management = AsyncAccountManagementClient(client_wrapper=self._client_wrapper)
        return self._account_management

    @property
    def alias(self):
        if self._alias is None:
            from .alias.client import AsyncAliasClient

            self._alias = AsyncAliasClient(client_wrapper=self._client_wrapper)
        return self._alias

    @property
    def shares_upload(self):
        if self._shares_upload is None:
            from .shares_upload.client import AsyncSharesUploadClient

            self._shares_upload = AsyncSharesUploadClient(client_wrapper=self._client_wrapper)
        return self._shares_upload

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import AsyncSharesClient

            self._shares = AsyncSharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def shares_public(self):
        if self._shares_public is None:
            from .shares_public.client import AsyncSharesPublicClient

            self._shares_public = AsyncSharesPublicClient(client_wrapper=self._client_wrapper)
        return self._shares_public

    @property
    def mail(self):
        if self._mail is None:
            from .mail.client import AsyncMailClient

            self._mail = AsyncMailClient(client_wrapper=self._client_wrapper)
        return self._mail


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
