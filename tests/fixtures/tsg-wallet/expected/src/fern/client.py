

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .credentials.client import AsyncCredentialsClient, CredentialsClient
    from .dcp_credential_issuance.client import AsyncDcpCredentialIssuanceClient, DcpCredentialIssuanceClient
    from .did_web.client import AsyncDidWebClient, DidWebClient
    from .health.client import AsyncHealthClient, HealthClient
    from .issuance_management.client import AsyncIssuanceManagementClient, IssuanceManagementClient
    from .issue_configurations.client import AsyncIssueConfigurationsClient, IssueConfigurationsClient
    from .keys.client import AsyncKeysClient, KeysClient
    from .management_credentials.client import AsyncManagementCredentialsClient, ManagementCredentialsClient
    from .management_did.client import AsyncManagementDidClient, ManagementDidClient
    from .management_gaia_x_credentials.client import (
        AsyncManagementGaiaXCredentialsClient,
        ManagementGaiaXCredentialsClient,
    )
    from .management_issue_configurations.client import (
        AsyncManagementIssueConfigurationsClient,
        ManagementIssueConfigurationsClient,
    )
    from .management_keys.client import AsyncManagementKeysClient, ManagementKeysClient
    from .management_presentation.client import AsyncManagementPresentationClient, ManagementPresentationClient
    from .management_signatures.client import AsyncManagementSignaturesClient, ManagementSignaturesClient
    from .oid4vp.client import AsyncOid4VpClient, Oid4VpClient
    from .open_id4verifiable_credential_issuance.client import (
        AsyncOpenId4VerifiableCredentialIssuanceClient,
        OpenId4VerifiableCredentialIssuanceClient,
    )
    from .presentation_dcp.client import AsyncPresentationDcpClient, PresentationDcpClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .status.client import AsyncStatusClient, StatusClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._health: typing.Optional[HealthClient] = None
        self._settings: typing.Optional[SettingsClient] = None
        self._status: typing.Optional[StatusClient] = None
        self._management_presentation: typing.Optional[ManagementPresentationClient] = None
        self._presentation_dcp: typing.Optional[PresentationDcpClient] = None
        self._oid4vp: typing.Optional[Oid4VpClient] = None
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._credentials: typing.Optional[CredentialsClient] = None
        self._management_credentials: typing.Optional[ManagementCredentialsClient] = None
        self._management_gaia_x_credentials: typing.Optional[ManagementGaiaXCredentialsClient] = None
        self._management_did: typing.Optional[ManagementDidClient] = None
        self._did_web: typing.Optional[DidWebClient] = None
        self._keys: typing.Optional[KeysClient] = None
        self._management_keys: typing.Optional[ManagementKeysClient] = None
        self._management_signatures: typing.Optional[ManagementSignaturesClient] = None
        self._issue_configurations: typing.Optional[IssueConfigurationsClient] = None
        self._management_issue_configurations: typing.Optional[ManagementIssueConfigurationsClient] = None
        self._issuance_management: typing.Optional[IssuanceManagementClient] = None
        self._dcp_credential_issuance: typing.Optional[DcpCredentialIssuanceClient] = None
        self._open_id4verifiable_credential_issuance: typing.Optional[OpenId4VerifiableCredentialIssuanceClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def status(self):
        if self._status is None:
            from .status.client import StatusClient

            self._status = StatusClient(client_wrapper=self._client_wrapper)
        return self._status

    @property
    def management_presentation(self):
        if self._management_presentation is None:
            from .management_presentation.client import ManagementPresentationClient

            self._management_presentation = ManagementPresentationClient(client_wrapper=self._client_wrapper)
        return self._management_presentation

    @property
    def presentation_dcp(self):
        if self._presentation_dcp is None:
            from .presentation_dcp.client import PresentationDcpClient

            self._presentation_dcp = PresentationDcpClient(client_wrapper=self._client_wrapper)
        return self._presentation_dcp

    @property
    def oid4vp(self):
        if self._oid4vp is None:
            from .oid4vp.client import Oid4VpClient

            self._oid4vp = Oid4VpClient(client_wrapper=self._client_wrapper)
        return self._oid4vp

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def credentials(self):
        if self._credentials is None:
            from .credentials.client import CredentialsClient

            self._credentials = CredentialsClient(client_wrapper=self._client_wrapper)
        return self._credentials

    @property
    def management_credentials(self):
        if self._management_credentials is None:
            from .management_credentials.client import ManagementCredentialsClient

            self._management_credentials = ManagementCredentialsClient(client_wrapper=self._client_wrapper)
        return self._management_credentials

    @property
    def management_gaia_x_credentials(self):
        if self._management_gaia_x_credentials is None:
            from .management_gaia_x_credentials.client import ManagementGaiaXCredentialsClient

            self._management_gaia_x_credentials = ManagementGaiaXCredentialsClient(client_wrapper=self._client_wrapper)
        return self._management_gaia_x_credentials

    @property
    def management_did(self):
        if self._management_did is None:
            from .management_did.client import ManagementDidClient

            self._management_did = ManagementDidClient(client_wrapper=self._client_wrapper)
        return self._management_did

    @property
    def did_web(self):
        if self._did_web is None:
            from .did_web.client import DidWebClient

            self._did_web = DidWebClient(client_wrapper=self._client_wrapper)
        return self._did_web

    @property
    def keys(self):
        if self._keys is None:
            from .keys.client import KeysClient

            self._keys = KeysClient(client_wrapper=self._client_wrapper)
        return self._keys

    @property
    def management_keys(self):
        if self._management_keys is None:
            from .management_keys.client import ManagementKeysClient

            self._management_keys = ManagementKeysClient(client_wrapper=self._client_wrapper)
        return self._management_keys

    @property
    def management_signatures(self):
        if self._management_signatures is None:
            from .management_signatures.client import ManagementSignaturesClient

            self._management_signatures = ManagementSignaturesClient(client_wrapper=self._client_wrapper)
        return self._management_signatures

    @property
    def issue_configurations(self):
        if self._issue_configurations is None:
            from .issue_configurations.client import IssueConfigurationsClient

            self._issue_configurations = IssueConfigurationsClient(client_wrapper=self._client_wrapper)
        return self._issue_configurations

    @property
    def management_issue_configurations(self):
        if self._management_issue_configurations is None:
            from .management_issue_configurations.client import ManagementIssueConfigurationsClient

            self._management_issue_configurations = ManagementIssueConfigurationsClient(
                client_wrapper=self._client_wrapper
            )
        return self._management_issue_configurations

    @property
    def issuance_management(self):
        if self._issuance_management is None:
            from .issuance_management.client import IssuanceManagementClient

            self._issuance_management = IssuanceManagementClient(client_wrapper=self._client_wrapper)
        return self._issuance_management

    @property
    def dcp_credential_issuance(self):
        if self._dcp_credential_issuance is None:
            from .dcp_credential_issuance.client import DcpCredentialIssuanceClient

            self._dcp_credential_issuance = DcpCredentialIssuanceClient(client_wrapper=self._client_wrapper)
        return self._dcp_credential_issuance

    @property
    def open_id4verifiable_credential_issuance(self):
        if self._open_id4verifiable_credential_issuance is None:
            from .open_id4verifiable_credential_issuance.client import (
                OpenId4VerifiableCredentialIssuanceClient,
            )

            self._open_id4verifiable_credential_issuance = OpenId4VerifiableCredentialIssuanceClient(
                client_wrapper=self._client_wrapper
            )
        return self._open_id4verifiable_credential_issuance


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
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
            base_url=base_url,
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
        self._health: typing.Optional[AsyncHealthClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None
        self._status: typing.Optional[AsyncStatusClient] = None
        self._management_presentation: typing.Optional[AsyncManagementPresentationClient] = None
        self._presentation_dcp: typing.Optional[AsyncPresentationDcpClient] = None
        self._oid4vp: typing.Optional[AsyncOid4VpClient] = None
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._credentials: typing.Optional[AsyncCredentialsClient] = None
        self._management_credentials: typing.Optional[AsyncManagementCredentialsClient] = None
        self._management_gaia_x_credentials: typing.Optional[AsyncManagementGaiaXCredentialsClient] = None
        self._management_did: typing.Optional[AsyncManagementDidClient] = None
        self._did_web: typing.Optional[AsyncDidWebClient] = None
        self._keys: typing.Optional[AsyncKeysClient] = None
        self._management_keys: typing.Optional[AsyncManagementKeysClient] = None
        self._management_signatures: typing.Optional[AsyncManagementSignaturesClient] = None
        self._issue_configurations: typing.Optional[AsyncIssueConfigurationsClient] = None
        self._management_issue_configurations: typing.Optional[AsyncManagementIssueConfigurationsClient] = None
        self._issuance_management: typing.Optional[AsyncIssuanceManagementClient] = None
        self._dcp_credential_issuance: typing.Optional[AsyncDcpCredentialIssuanceClient] = None
        self._open_id4verifiable_credential_issuance: typing.Optional[
            AsyncOpenId4VerifiableCredentialIssuanceClient
        ] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings

    @property
    def status(self):
        if self._status is None:
            from .status.client import AsyncStatusClient

            self._status = AsyncStatusClient(client_wrapper=self._client_wrapper)
        return self._status

    @property
    def management_presentation(self):
        if self._management_presentation is None:
            from .management_presentation.client import AsyncManagementPresentationClient

            self._management_presentation = AsyncManagementPresentationClient(client_wrapper=self._client_wrapper)
        return self._management_presentation

    @property
    def presentation_dcp(self):
        if self._presentation_dcp is None:
            from .presentation_dcp.client import AsyncPresentationDcpClient

            self._presentation_dcp = AsyncPresentationDcpClient(client_wrapper=self._client_wrapper)
        return self._presentation_dcp

    @property
    def oid4vp(self):
        if self._oid4vp is None:
            from .oid4vp.client import AsyncOid4VpClient

            self._oid4vp = AsyncOid4VpClient(client_wrapper=self._client_wrapper)
        return self._oid4vp

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def credentials(self):
        if self._credentials is None:
            from .credentials.client import AsyncCredentialsClient

            self._credentials = AsyncCredentialsClient(client_wrapper=self._client_wrapper)
        return self._credentials

    @property
    def management_credentials(self):
        if self._management_credentials is None:
            from .management_credentials.client import AsyncManagementCredentialsClient

            self._management_credentials = AsyncManagementCredentialsClient(client_wrapper=self._client_wrapper)
        return self._management_credentials

    @property
    def management_gaia_x_credentials(self):
        if self._management_gaia_x_credentials is None:
            from .management_gaia_x_credentials.client import AsyncManagementGaiaXCredentialsClient

            self._management_gaia_x_credentials = AsyncManagementGaiaXCredentialsClient(
                client_wrapper=self._client_wrapper
            )
        return self._management_gaia_x_credentials

    @property
    def management_did(self):
        if self._management_did is None:
            from .management_did.client import AsyncManagementDidClient

            self._management_did = AsyncManagementDidClient(client_wrapper=self._client_wrapper)
        return self._management_did

    @property
    def did_web(self):
        if self._did_web is None:
            from .did_web.client import AsyncDidWebClient

            self._did_web = AsyncDidWebClient(client_wrapper=self._client_wrapper)
        return self._did_web

    @property
    def keys(self):
        if self._keys is None:
            from .keys.client import AsyncKeysClient

            self._keys = AsyncKeysClient(client_wrapper=self._client_wrapper)
        return self._keys

    @property
    def management_keys(self):
        if self._management_keys is None:
            from .management_keys.client import AsyncManagementKeysClient

            self._management_keys = AsyncManagementKeysClient(client_wrapper=self._client_wrapper)
        return self._management_keys

    @property
    def management_signatures(self):
        if self._management_signatures is None:
            from .management_signatures.client import AsyncManagementSignaturesClient

            self._management_signatures = AsyncManagementSignaturesClient(client_wrapper=self._client_wrapper)
        return self._management_signatures

    @property
    def issue_configurations(self):
        if self._issue_configurations is None:
            from .issue_configurations.client import AsyncIssueConfigurationsClient

            self._issue_configurations = AsyncIssueConfigurationsClient(client_wrapper=self._client_wrapper)
        return self._issue_configurations

    @property
    def management_issue_configurations(self):
        if self._management_issue_configurations is None:
            from .management_issue_configurations.client import AsyncManagementIssueConfigurationsClient

            self._management_issue_configurations = AsyncManagementIssueConfigurationsClient(
                client_wrapper=self._client_wrapper
            )
        return self._management_issue_configurations

    @property
    def issuance_management(self):
        if self._issuance_management is None:
            from .issuance_management.client import AsyncIssuanceManagementClient

            self._issuance_management = AsyncIssuanceManagementClient(client_wrapper=self._client_wrapper)
        return self._issuance_management

    @property
    def dcp_credential_issuance(self):
        if self._dcp_credential_issuance is None:
            from .dcp_credential_issuance.client import AsyncDcpCredentialIssuanceClient

            self._dcp_credential_issuance = AsyncDcpCredentialIssuanceClient(client_wrapper=self._client_wrapper)
        return self._dcp_credential_issuance

    @property
    def open_id4verifiable_credential_issuance(self):
        if self._open_id4verifiable_credential_issuance is None:
            from .open_id4verifiable_credential_issuance.client import (
                AsyncOpenId4VerifiableCredentialIssuanceClient,
            )

            self._open_id4verifiable_credential_issuance = AsyncOpenId4VerifiableCredentialIssuanceClient(
                client_wrapper=self._client_wrapper
            )
        return self._open_id4verifiable_credential_issuance
