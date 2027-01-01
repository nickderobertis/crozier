

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.dfsp_status import DfspStatus

if typing.TYPE_CHECKING:
    from .api_credentials.client import ApiCredentialsClient, AsyncApiCredentialsClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .dfsp_certificate_authority.client import AsyncDfspCertificateAuthorityClient, DfspCertificateAuthorityClient
    from .dfsp_client_certificate.client import AsyncDfspClientCertificateClient, DfspClientCertificateClient
    from .dfsp_config.client import AsyncDfspConfigClient, DfspConfigClient
    from .dfsp_endpoint_configuration.client import (
        AsyncDfspEndpointConfigurationClient,
        DfspEndpointConfigurationClient,
    )
    from .dfsp_server_certificates_configuration.client import (
        AsyncDfspServerCertificatesConfigurationClient,
        DfspServerCertificatesConfigurationClient,
    )
    from .external_dfs_ps_jws_certificates_configuration.client import (
        AsyncExternalDfsPsJwsCertificatesConfigurationClient,
        ExternalDfsPsJwsCertificatesConfigurationClient,
    )
    from .health.client import AsyncHealthClient, HealthClient
    from .hub_certificate_authority.client import AsyncHubCertificateAuthorityClient, HubCertificateAuthorityClient
    from .hub_client_certificate.client import AsyncHubClientCertificateClient, HubClientCertificateClient
    from .hub_endpoint_configuration.client import AsyncHubEndpointConfigurationClient, HubEndpointConfigurationClient
    from .hub_server_certificates_configuration.client import (
        AsyncHubServerCertificatesConfigurationClient,
        HubServerCertificatesConfigurationClient,
    )
    from .jws_certificates_configuration.client import (
        AsyncJwsCertificatesConfigurationClient,
        JwsCertificatesConfigurationClient,
    )
    from .monetaryzones.client import AsyncMonetaryzonesClient, MonetaryzonesClient
    from .states.client import AsyncStatesClient, StatesClient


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
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._health: typing.Optional[HealthClient] = None
        self._hub_endpoint_configuration: typing.Optional[HubEndpointConfigurationClient] = None
        self._hub_server_certificates_configuration: typing.Optional[HubServerCertificatesConfigurationClient] = None
        self._hub_certificate_authority: typing.Optional[HubCertificateAuthorityClient] = None
        self._jws_certificates_configuration: typing.Optional[JwsCertificatesConfigurationClient] = None
        self._external_dfs_ps_jws_certificates_configuration: typing.Optional[
            ExternalDfsPsJwsCertificatesConfigurationClient
        ] = None
        self._dfsp_config: typing.Optional[DfspConfigClient] = None
        self._dfsp_endpoint_configuration: typing.Optional[DfspEndpointConfigurationClient] = None
        self._dfsp_server_certificates_configuration: typing.Optional[DfspServerCertificatesConfigurationClient] = None
        self._dfsp_certificate_authority: typing.Optional[DfspCertificateAuthorityClient] = None
        self._dfsp_client_certificate: typing.Optional[DfspClientCertificateClient] = None
        self._hub_client_certificate: typing.Optional[HubClientCertificateClient] = None
        self._states: typing.Optional[StatesClient] = None
        self._api_credentials: typing.Optional[ApiCredentialsClient] = None
        self._monetaryzones: typing.Optional[MonetaryzonesClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get_dfsp_status(self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DfspStatus:
        """
        Retrieves dfsp status by phase and step completion

        Parameters
        ----------
        dfsp_id : str
            ID of the dfsp to get satus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DfspStatus
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_dfsp_status(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_dfsp_status(dfsp_id, request_options=request_options)
        return _response.data

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def hub_endpoint_configuration(self):
        if self._hub_endpoint_configuration is None:
            from .hub_endpoint_configuration.client import HubEndpointConfigurationClient

            self._hub_endpoint_configuration = HubEndpointConfigurationClient(client_wrapper=self._client_wrapper)
        return self._hub_endpoint_configuration

    @property
    def hub_server_certificates_configuration(self):
        if self._hub_server_certificates_configuration is None:
            from .hub_server_certificates_configuration.client import (
                HubServerCertificatesConfigurationClient,
            )

            self._hub_server_certificates_configuration = HubServerCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._hub_server_certificates_configuration

    @property
    def hub_certificate_authority(self):
        if self._hub_certificate_authority is None:
            from .hub_certificate_authority.client import HubCertificateAuthorityClient

            self._hub_certificate_authority = HubCertificateAuthorityClient(client_wrapper=self._client_wrapper)
        return self._hub_certificate_authority

    @property
    def jws_certificates_configuration(self):
        if self._jws_certificates_configuration is None:
            from .jws_certificates_configuration.client import JwsCertificatesConfigurationClient

            self._jws_certificates_configuration = JwsCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._jws_certificates_configuration

    @property
    def external_dfs_ps_jws_certificates_configuration(self):
        if self._external_dfs_ps_jws_certificates_configuration is None:
            from .external_dfs_ps_jws_certificates_configuration.client import (
                ExternalDfsPsJwsCertificatesConfigurationClient,
            )

            self._external_dfs_ps_jws_certificates_configuration = ExternalDfsPsJwsCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._external_dfs_ps_jws_certificates_configuration

    @property
    def dfsp_config(self):
        if self._dfsp_config is None:
            from .dfsp_config.client import DfspConfigClient

            self._dfsp_config = DfspConfigClient(client_wrapper=self._client_wrapper)
        return self._dfsp_config

    @property
    def dfsp_endpoint_configuration(self):
        if self._dfsp_endpoint_configuration is None:
            from .dfsp_endpoint_configuration.client import DfspEndpointConfigurationClient

            self._dfsp_endpoint_configuration = DfspEndpointConfigurationClient(client_wrapper=self._client_wrapper)
        return self._dfsp_endpoint_configuration

    @property
    def dfsp_server_certificates_configuration(self):
        if self._dfsp_server_certificates_configuration is None:
            from .dfsp_server_certificates_configuration.client import (
                DfspServerCertificatesConfigurationClient,
            )

            self._dfsp_server_certificates_configuration = DfspServerCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._dfsp_server_certificates_configuration

    @property
    def dfsp_certificate_authority(self):
        if self._dfsp_certificate_authority is None:
            from .dfsp_certificate_authority.client import DfspCertificateAuthorityClient

            self._dfsp_certificate_authority = DfspCertificateAuthorityClient(client_wrapper=self._client_wrapper)
        return self._dfsp_certificate_authority

    @property
    def dfsp_client_certificate(self):
        if self._dfsp_client_certificate is None:
            from .dfsp_client_certificate.client import DfspClientCertificateClient

            self._dfsp_client_certificate = DfspClientCertificateClient(client_wrapper=self._client_wrapper)
        return self._dfsp_client_certificate

    @property
    def hub_client_certificate(self):
        if self._hub_client_certificate is None:
            from .hub_client_certificate.client import HubClientCertificateClient

            self._hub_client_certificate = HubClientCertificateClient(client_wrapper=self._client_wrapper)
        return self._hub_client_certificate

    @property
    def states(self):
        if self._states is None:
            from .states.client import StatesClient

            self._states = StatesClient(client_wrapper=self._client_wrapper)
        return self._states

    @property
    def api_credentials(self):
        if self._api_credentials is None:
            from .api_credentials.client import ApiCredentialsClient

            self._api_credentials = ApiCredentialsClient(client_wrapper=self._client_wrapper)
        return self._api_credentials

    @property
    def monetaryzones(self):
        if self._monetaryzones is None:
            from .monetaryzones.client import MonetaryzonesClient

            self._monetaryzones = MonetaryzonesClient(client_wrapper=self._client_wrapper)
        return self._monetaryzones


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
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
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
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._health: typing.Optional[AsyncHealthClient] = None
        self._hub_endpoint_configuration: typing.Optional[AsyncHubEndpointConfigurationClient] = None
        self._hub_server_certificates_configuration: typing.Optional[AsyncHubServerCertificatesConfigurationClient] = (
            None
        )
        self._hub_certificate_authority: typing.Optional[AsyncHubCertificateAuthorityClient] = None
        self._jws_certificates_configuration: typing.Optional[AsyncJwsCertificatesConfigurationClient] = None
        self._external_dfs_ps_jws_certificates_configuration: typing.Optional[
            AsyncExternalDfsPsJwsCertificatesConfigurationClient
        ] = None
        self._dfsp_config: typing.Optional[AsyncDfspConfigClient] = None
        self._dfsp_endpoint_configuration: typing.Optional[AsyncDfspEndpointConfigurationClient] = None
        self._dfsp_server_certificates_configuration: typing.Optional[
            AsyncDfspServerCertificatesConfigurationClient
        ] = None
        self._dfsp_certificate_authority: typing.Optional[AsyncDfspCertificateAuthorityClient] = None
        self._dfsp_client_certificate: typing.Optional[AsyncDfspClientCertificateClient] = None
        self._hub_client_certificate: typing.Optional[AsyncHubClientCertificateClient] = None
        self._states: typing.Optional[AsyncStatesClient] = None
        self._api_credentials: typing.Optional[AsyncApiCredentialsClient] = None
        self._monetaryzones: typing.Optional[AsyncMonetaryzonesClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get_dfsp_status(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DfspStatus:
        """
        Retrieves dfsp status by phase and step completion

        Parameters
        ----------
        dfsp_id : str
            ID of the dfsp to get satus

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DfspStatus
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_dfsp_status(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsp_status(dfsp_id, request_options=request_options)
        return _response.data

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def hub_endpoint_configuration(self):
        if self._hub_endpoint_configuration is None:
            from .hub_endpoint_configuration.client import AsyncHubEndpointConfigurationClient

            self._hub_endpoint_configuration = AsyncHubEndpointConfigurationClient(client_wrapper=self._client_wrapper)
        return self._hub_endpoint_configuration

    @property
    def hub_server_certificates_configuration(self):
        if self._hub_server_certificates_configuration is None:
            from .hub_server_certificates_configuration.client import (
                AsyncHubServerCertificatesConfigurationClient,
            )

            self._hub_server_certificates_configuration = AsyncHubServerCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._hub_server_certificates_configuration

    @property
    def hub_certificate_authority(self):
        if self._hub_certificate_authority is None:
            from .hub_certificate_authority.client import AsyncHubCertificateAuthorityClient

            self._hub_certificate_authority = AsyncHubCertificateAuthorityClient(client_wrapper=self._client_wrapper)
        return self._hub_certificate_authority

    @property
    def jws_certificates_configuration(self):
        if self._jws_certificates_configuration is None:
            from .jws_certificates_configuration.client import AsyncJwsCertificatesConfigurationClient

            self._jws_certificates_configuration = AsyncJwsCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._jws_certificates_configuration

    @property
    def external_dfs_ps_jws_certificates_configuration(self):
        if self._external_dfs_ps_jws_certificates_configuration is None:
            from .external_dfs_ps_jws_certificates_configuration.client import (
                AsyncExternalDfsPsJwsCertificatesConfigurationClient,
            )

            self._external_dfs_ps_jws_certificates_configuration = AsyncExternalDfsPsJwsCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._external_dfs_ps_jws_certificates_configuration

    @property
    def dfsp_config(self):
        if self._dfsp_config is None:
            from .dfsp_config.client import AsyncDfspConfigClient

            self._dfsp_config = AsyncDfspConfigClient(client_wrapper=self._client_wrapper)
        return self._dfsp_config

    @property
    def dfsp_endpoint_configuration(self):
        if self._dfsp_endpoint_configuration is None:
            from .dfsp_endpoint_configuration.client import AsyncDfspEndpointConfigurationClient

            self._dfsp_endpoint_configuration = AsyncDfspEndpointConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._dfsp_endpoint_configuration

    @property
    def dfsp_server_certificates_configuration(self):
        if self._dfsp_server_certificates_configuration is None:
            from .dfsp_server_certificates_configuration.client import (
                AsyncDfspServerCertificatesConfigurationClient,
            )

            self._dfsp_server_certificates_configuration = AsyncDfspServerCertificatesConfigurationClient(
                client_wrapper=self._client_wrapper
            )
        return self._dfsp_server_certificates_configuration

    @property
    def dfsp_certificate_authority(self):
        if self._dfsp_certificate_authority is None:
            from .dfsp_certificate_authority.client import AsyncDfspCertificateAuthorityClient

            self._dfsp_certificate_authority = AsyncDfspCertificateAuthorityClient(client_wrapper=self._client_wrapper)
        return self._dfsp_certificate_authority

    @property
    def dfsp_client_certificate(self):
        if self._dfsp_client_certificate is None:
            from .dfsp_client_certificate.client import AsyncDfspClientCertificateClient

            self._dfsp_client_certificate = AsyncDfspClientCertificateClient(client_wrapper=self._client_wrapper)
        return self._dfsp_client_certificate

    @property
    def hub_client_certificate(self):
        if self._hub_client_certificate is None:
            from .hub_client_certificate.client import AsyncHubClientCertificateClient

            self._hub_client_certificate = AsyncHubClientCertificateClient(client_wrapper=self._client_wrapper)
        return self._hub_client_certificate

    @property
    def states(self):
        if self._states is None:
            from .states.client import AsyncStatesClient

            self._states = AsyncStatesClient(client_wrapper=self._client_wrapper)
        return self._states

    @property
    def api_credentials(self):
        if self._api_credentials is None:
            from .api_credentials.client import AsyncApiCredentialsClient

            self._api_credentials = AsyncApiCredentialsClient(client_wrapper=self._client_wrapper)
        return self._api_credentials

    @property
    def monetaryzones(self):
        if self._monetaryzones is None:
            from .monetaryzones.client import AsyncMonetaryzonesClient

            self._monetaryzones = AsyncMonetaryzonesClient(client_wrapper=self._client_wrapper)
        return self._monetaryzones


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
