

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .api_token_controller.client import ApiTokenControllerClient, AsyncApiTokenControllerClient
    from .audit_controller.client import AsyncAuditControllerClient, AuditControllerClient
    from .authentications.client import AsyncAuthenticationsClient, AuthenticationsClient
    from .organization_controller.client import AsyncOrganizationControllerClient, OrganizationControllerClient
    from .organization_policy_controller.client import (
        AsyncOrganizationPolicyControllerClient,
        OrganizationPolicyControllerClient,
    )
    from .role_controller.client import AsyncRoleControllerClient, RoleControllerClient
    from .status_controller.client import AsyncStatusControllerClient, StatusControllerClient
    from .user_controller.client import AsyncUserControllerClient, UserControllerClient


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
        self._api_token_controller: typing.Optional[ApiTokenControllerClient] = None
        self._audit_controller: typing.Optional[AuditControllerClient] = None
        self._authentications: typing.Optional[AuthenticationsClient] = None
        self._organization_controller: typing.Optional[OrganizationControllerClient] = None
        self._organization_policy_controller: typing.Optional[OrganizationPolicyControllerClient] = None
        self._role_controller: typing.Optional[RoleControllerClient] = None
        self._status_controller: typing.Optional[StatusControllerClient] = None
        self._user_controller: typing.Optional[UserControllerClient] = None

    @property
    def api_token_controller(self):
        if self._api_token_controller is None:
            from .api_token_controller.client import ApiTokenControllerClient

            self._api_token_controller = ApiTokenControllerClient(client_wrapper=self._client_wrapper)
        return self._api_token_controller

    @property
    def audit_controller(self):
        if self._audit_controller is None:
            from .audit_controller.client import AuditControllerClient

            self._audit_controller = AuditControllerClient(client_wrapper=self._client_wrapper)
        return self._audit_controller

    @property
    def authentications(self):
        if self._authentications is None:
            from .authentications.client import AuthenticationsClient

            self._authentications = AuthenticationsClient(client_wrapper=self._client_wrapper)
        return self._authentications

    @property
    def organization_controller(self):
        if self._organization_controller is None:
            from .organization_controller.client import OrganizationControllerClient

            self._organization_controller = OrganizationControllerClient(client_wrapper=self._client_wrapper)
        return self._organization_controller

    @property
    def organization_policy_controller(self):
        if self._organization_policy_controller is None:
            from .organization_policy_controller.client import OrganizationPolicyControllerClient

            self._organization_policy_controller = OrganizationPolicyControllerClient(
                client_wrapper=self._client_wrapper
            )
        return self._organization_policy_controller

    @property
    def role_controller(self):
        if self._role_controller is None:
            from .role_controller.client import RoleControllerClient

            self._role_controller = RoleControllerClient(client_wrapper=self._client_wrapper)
        return self._role_controller

    @property
    def status_controller(self):
        if self._status_controller is None:
            from .status_controller.client import StatusControllerClient

            self._status_controller = StatusControllerClient(client_wrapper=self._client_wrapper)
        return self._status_controller

    @property
    def user_controller(self):
        if self._user_controller is None:
            from .user_controller.client import UserControllerClient

            self._user_controller = UserControllerClient(client_wrapper=self._client_wrapper)
        return self._user_controller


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
        self._api_token_controller: typing.Optional[AsyncApiTokenControllerClient] = None
        self._audit_controller: typing.Optional[AsyncAuditControllerClient] = None
        self._authentications: typing.Optional[AsyncAuthenticationsClient] = None
        self._organization_controller: typing.Optional[AsyncOrganizationControllerClient] = None
        self._organization_policy_controller: typing.Optional[AsyncOrganizationPolicyControllerClient] = None
        self._role_controller: typing.Optional[AsyncRoleControllerClient] = None
        self._status_controller: typing.Optional[AsyncStatusControllerClient] = None
        self._user_controller: typing.Optional[AsyncUserControllerClient] = None

    @property
    def api_token_controller(self):
        if self._api_token_controller is None:
            from .api_token_controller.client import AsyncApiTokenControllerClient

            self._api_token_controller = AsyncApiTokenControllerClient(client_wrapper=self._client_wrapper)
        return self._api_token_controller

    @property
    def audit_controller(self):
        if self._audit_controller is None:
            from .audit_controller.client import AsyncAuditControllerClient

            self._audit_controller = AsyncAuditControllerClient(client_wrapper=self._client_wrapper)
        return self._audit_controller

    @property
    def authentications(self):
        if self._authentications is None:
            from .authentications.client import AsyncAuthenticationsClient

            self._authentications = AsyncAuthenticationsClient(client_wrapper=self._client_wrapper)
        return self._authentications

    @property
    def organization_controller(self):
        if self._organization_controller is None:
            from .organization_controller.client import AsyncOrganizationControllerClient

            self._organization_controller = AsyncOrganizationControllerClient(client_wrapper=self._client_wrapper)
        return self._organization_controller

    @property
    def organization_policy_controller(self):
        if self._organization_policy_controller is None:
            from .organization_policy_controller.client import AsyncOrganizationPolicyControllerClient

            self._organization_policy_controller = AsyncOrganizationPolicyControllerClient(
                client_wrapper=self._client_wrapper
            )
        return self._organization_policy_controller

    @property
    def role_controller(self):
        if self._role_controller is None:
            from .role_controller.client import AsyncRoleControllerClient

            self._role_controller = AsyncRoleControllerClient(client_wrapper=self._client_wrapper)
        return self._role_controller

    @property
    def status_controller(self):
        if self._status_controller is None:
            from .status_controller.client import AsyncStatusControllerClient

            self._status_controller = AsyncStatusControllerClient(client_wrapper=self._client_wrapper)
        return self._status_controller

    @property
    def user_controller(self):
        if self._user_controller is None:
            from .user_controller.client import AsyncUserControllerClient

            self._user_controller = AsyncUserControllerClient(client_wrapper=self._client_wrapper)
        return self._user_controller


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
