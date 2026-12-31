

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .connections_management.client import AsyncConnectionsManagementClient, ConnectionsManagementClient
    from .did.client import AsyncDidClient, DidClient
    from .did_registrar.client import AsyncDidRegistrarClient, DidRegistrarClient
    from .issue_credentials_protocol.client import AsyncIssueCredentialsProtocolClient, IssueCredentialsProtocolClient
    from .present_proof.client import AsyncPresentProofClient, PresentProofClient
    from .schema_registry.client import AsyncSchemaRegistryClient, SchemaRegistryClient
    from .system.client import AsyncSystemClient, SystemClient
    from .verification.client import AsyncVerificationClient, VerificationClient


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

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._schema_registry: typing.Optional[SchemaRegistryClient] = None
        self._verification: typing.Optional[VerificationClient] = None
        self._connections_management: typing.Optional[ConnectionsManagementClient] = None
        self._did: typing.Optional[DidClient] = None
        self._did_registrar: typing.Optional[DidRegistrarClient] = None
        self._issue_credentials_protocol: typing.Optional[IssueCredentialsProtocolClient] = None
        self._present_proof: typing.Optional[PresentProofClient] = None
        self._system: typing.Optional[SystemClient] = None

    @property
    def schema_registry(self):
        if self._schema_registry is None:
            from .schema_registry.client import SchemaRegistryClient

            self._schema_registry = SchemaRegistryClient(client_wrapper=self._client_wrapper)
        return self._schema_registry

    @property
    def verification(self):
        if self._verification is None:
            from .verification.client import VerificationClient

            self._verification = VerificationClient(client_wrapper=self._client_wrapper)
        return self._verification

    @property
    def connections_management(self):
        if self._connections_management is None:
            from .connections_management.client import ConnectionsManagementClient

            self._connections_management = ConnectionsManagementClient(client_wrapper=self._client_wrapper)
        return self._connections_management

    @property
    def did(self):
        if self._did is None:
            from .did.client import DidClient

            self._did = DidClient(client_wrapper=self._client_wrapper)
        return self._did

    @property
    def did_registrar(self):
        if self._did_registrar is None:
            from .did_registrar.client import DidRegistrarClient

            self._did_registrar = DidRegistrarClient(client_wrapper=self._client_wrapper)
        return self._did_registrar

    @property
    def issue_credentials_protocol(self):
        if self._issue_credentials_protocol is None:
            from .issue_credentials_protocol.client import IssueCredentialsProtocolClient

            self._issue_credentials_protocol = IssueCredentialsProtocolClient(client_wrapper=self._client_wrapper)
        return self._issue_credentials_protocol

    @property
    def present_proof(self):
        if self._present_proof is None:
            from .present_proof.client import PresentProofClient

            self._present_proof = PresentProofClient(client_wrapper=self._client_wrapper)
        return self._present_proof

    @property
    def system(self):
        if self._system is None:
            from .system.client import SystemClient

            self._system = SystemClient(client_wrapper=self._client_wrapper)
        return self._system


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

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._schema_registry: typing.Optional[AsyncSchemaRegistryClient] = None
        self._verification: typing.Optional[AsyncVerificationClient] = None
        self._connections_management: typing.Optional[AsyncConnectionsManagementClient] = None
        self._did: typing.Optional[AsyncDidClient] = None
        self._did_registrar: typing.Optional[AsyncDidRegistrarClient] = None
        self._issue_credentials_protocol: typing.Optional[AsyncIssueCredentialsProtocolClient] = None
        self._present_proof: typing.Optional[AsyncPresentProofClient] = None
        self._system: typing.Optional[AsyncSystemClient] = None

    @property
    def schema_registry(self):
        if self._schema_registry is None:
            from .schema_registry.client import AsyncSchemaRegistryClient

            self._schema_registry = AsyncSchemaRegistryClient(client_wrapper=self._client_wrapper)
        return self._schema_registry

    @property
    def verification(self):
        if self._verification is None:
            from .verification.client import AsyncVerificationClient

            self._verification = AsyncVerificationClient(client_wrapper=self._client_wrapper)
        return self._verification

    @property
    def connections_management(self):
        if self._connections_management is None:
            from .connections_management.client import AsyncConnectionsManagementClient

            self._connections_management = AsyncConnectionsManagementClient(client_wrapper=self._client_wrapper)
        return self._connections_management

    @property
    def did(self):
        if self._did is None:
            from .did.client import AsyncDidClient

            self._did = AsyncDidClient(client_wrapper=self._client_wrapper)
        return self._did

    @property
    def did_registrar(self):
        if self._did_registrar is None:
            from .did_registrar.client import AsyncDidRegistrarClient

            self._did_registrar = AsyncDidRegistrarClient(client_wrapper=self._client_wrapper)
        return self._did_registrar

    @property
    def issue_credentials_protocol(self):
        if self._issue_credentials_protocol is None:
            from .issue_credentials_protocol.client import AsyncIssueCredentialsProtocolClient

            self._issue_credentials_protocol = AsyncIssueCredentialsProtocolClient(client_wrapper=self._client_wrapper)
        return self._issue_credentials_protocol

    @property
    def present_proof(self):
        if self._present_proof is None:
            from .present_proof.client import AsyncPresentProofClient

            self._present_proof = AsyncPresentProofClient(client_wrapper=self._client_wrapper)
        return self._present_proof

    @property
    def system(self):
        if self._system is None:
            from .system.client import AsyncSystemClient

            self._system = AsyncSystemClient(client_wrapper=self._client_wrapper)
        return self._system


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
