

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .application.client import ApplicationClient, AsyncApplicationClient
    from .application_template.client import ApplicationTemplateClient, AsyncApplicationTemplateClient
    from .catalog.client import AsyncCatalogClient, CatalogClient
    from .certificates.client import AsyncCertificatesClient, CertificatesClient
    from .cluster.client import AsyncClusterClient, ClusterClient
    from .config_map.client import AsyncConfigMapClient, ConfigMapClient
    from .controller.client import AsyncControllerClient, ControllerClient
    from .diagnostics.client import AsyncDiagnosticsClient, DiagnosticsClient
    from .edge_resource.client import AsyncEdgeResourceClient, EdgeResourceClient
    from .events.client import AsyncEventsClient, EventsClient
    from .io_fog.client import AsyncIoFogClient, IoFogClient
    from .microservices.client import AsyncMicroservicesClient, MicroservicesClient
    from .nats.client import AsyncNatsClient, NatsClient
    from .registries.client import AsyncRegistriesClient, RegistriesClient
    from .role_bindings.client import AsyncRoleBindingsClient, RoleBindingsClient
    from .roles.client import AsyncRolesClient, RolesClient
    from .secrets.client import AsyncSecretsClient, SecretsClient
    from .service_accounts.client import AsyncServiceAccountsClient, ServiceAccountsClient
    from .services.client import AsyncServicesClient, ServicesClient
    from .tunnel.client import AsyncTunnelClient, TunnelClient
    from .user.client import AsyncUserClient, UserClient
    from .volume_mounts.client import AsyncVolumeMountsClient, VolumeMountsClient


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
        self._controller: typing.Optional[ControllerClient] = None
        self._io_fog: typing.Optional[IoFogClient] = None
        self._application: typing.Optional[ApplicationClient] = None
        self._cluster: typing.Optional[ClusterClient] = None
        self._application_template: typing.Optional[ApplicationTemplateClient] = None
        self._catalog: typing.Optional[CatalogClient] = None
        self._microservices: typing.Optional[MicroservicesClient] = None
        self._diagnostics: typing.Optional[DiagnosticsClient] = None
        self._tunnel: typing.Optional[TunnelClient] = None
        self._registries: typing.Optional[RegistriesClient] = None
        self._user: typing.Optional[UserClient] = None
        self._edge_resource: typing.Optional[EdgeResourceClient] = None
        self._secrets: typing.Optional[SecretsClient] = None
        self._certificates: typing.Optional[CertificatesClient] = None
        self._services: typing.Optional[ServicesClient] = None
        self._config_map: typing.Optional[ConfigMapClient] = None
        self._volume_mounts: typing.Optional[VolumeMountsClient] = None
        self._events: typing.Optional[EventsClient] = None
        self._roles: typing.Optional[RolesClient] = None
        self._role_bindings: typing.Optional[RoleBindingsClient] = None
        self._service_accounts: typing.Optional[ServiceAccountsClient] = None
        self._nats: typing.Optional[NatsClient] = None

    @property
    def controller(self):
        if self._controller is None:
            from .controller.client import ControllerClient

            self._controller = ControllerClient(client_wrapper=self._client_wrapper)
        return self._controller

    @property
    def io_fog(self):
        if self._io_fog is None:
            from .io_fog.client import IoFogClient

            self._io_fog = IoFogClient(client_wrapper=self._client_wrapper)
        return self._io_fog

    @property
    def application(self):
        if self._application is None:
            from .application.client import ApplicationClient

            self._application = ApplicationClient(client_wrapper=self._client_wrapper)
        return self._application

    @property
    def cluster(self):
        if self._cluster is None:
            from .cluster.client import ClusterClient

            self._cluster = ClusterClient(client_wrapper=self._client_wrapper)
        return self._cluster

    @property
    def application_template(self):
        if self._application_template is None:
            from .application_template.client import ApplicationTemplateClient

            self._application_template = ApplicationTemplateClient(client_wrapper=self._client_wrapper)
        return self._application_template

    @property
    def catalog(self):
        if self._catalog is None:
            from .catalog.client import CatalogClient

            self._catalog = CatalogClient(client_wrapper=self._client_wrapper)
        return self._catalog

    @property
    def microservices(self):
        if self._microservices is None:
            from .microservices.client import MicroservicesClient

            self._microservices = MicroservicesClient(client_wrapper=self._client_wrapper)
        return self._microservices

    @property
    def diagnostics(self):
        if self._diagnostics is None:
            from .diagnostics.client import DiagnosticsClient

            self._diagnostics = DiagnosticsClient(client_wrapper=self._client_wrapper)
        return self._diagnostics

    @property
    def tunnel(self):
        if self._tunnel is None:
            from .tunnel.client import TunnelClient

            self._tunnel = TunnelClient(client_wrapper=self._client_wrapper)
        return self._tunnel

    @property
    def registries(self):
        if self._registries is None:
            from .registries.client import RegistriesClient

            self._registries = RegistriesClient(client_wrapper=self._client_wrapper)
        return self._registries

    @property
    def user(self):
        if self._user is None:
            from .user.client import UserClient

            self._user = UserClient(client_wrapper=self._client_wrapper)
        return self._user

    @property
    def edge_resource(self):
        if self._edge_resource is None:
            from .edge_resource.client import EdgeResourceClient

            self._edge_resource = EdgeResourceClient(client_wrapper=self._client_wrapper)
        return self._edge_resource

    @property
    def secrets(self):
        if self._secrets is None:
            from .secrets.client import SecretsClient

            self._secrets = SecretsClient(client_wrapper=self._client_wrapper)
        return self._secrets

    @property
    def certificates(self):
        if self._certificates is None:
            from .certificates.client import CertificatesClient

            self._certificates = CertificatesClient(client_wrapper=self._client_wrapper)
        return self._certificates

    @property
    def services(self):
        if self._services is None:
            from .services.client import ServicesClient

            self._services = ServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def config_map(self):
        if self._config_map is None:
            from .config_map.client import ConfigMapClient

            self._config_map = ConfigMapClient(client_wrapper=self._client_wrapper)
        return self._config_map

    @property
    def volume_mounts(self):
        if self._volume_mounts is None:
            from .volume_mounts.client import VolumeMountsClient

            self._volume_mounts = VolumeMountsClient(client_wrapper=self._client_wrapper)
        return self._volume_mounts

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import RolesClient

            self._roles = RolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def role_bindings(self):
        if self._role_bindings is None:
            from .role_bindings.client import RoleBindingsClient

            self._role_bindings = RoleBindingsClient(client_wrapper=self._client_wrapper)
        return self._role_bindings

    @property
    def service_accounts(self):
        if self._service_accounts is None:
            from .service_accounts.client import ServiceAccountsClient

            self._service_accounts = ServiceAccountsClient(client_wrapper=self._client_wrapper)
        return self._service_accounts

    @property
    def nats(self):
        if self._nats is None:
            from .nats.client import NatsClient

            self._nats = NatsClient(client_wrapper=self._client_wrapper)
        return self._nats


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
        self._controller: typing.Optional[AsyncControllerClient] = None
        self._io_fog: typing.Optional[AsyncIoFogClient] = None
        self._application: typing.Optional[AsyncApplicationClient] = None
        self._cluster: typing.Optional[AsyncClusterClient] = None
        self._application_template: typing.Optional[AsyncApplicationTemplateClient] = None
        self._catalog: typing.Optional[AsyncCatalogClient] = None
        self._microservices: typing.Optional[AsyncMicroservicesClient] = None
        self._diagnostics: typing.Optional[AsyncDiagnosticsClient] = None
        self._tunnel: typing.Optional[AsyncTunnelClient] = None
        self._registries: typing.Optional[AsyncRegistriesClient] = None
        self._user: typing.Optional[AsyncUserClient] = None
        self._edge_resource: typing.Optional[AsyncEdgeResourceClient] = None
        self._secrets: typing.Optional[AsyncSecretsClient] = None
        self._certificates: typing.Optional[AsyncCertificatesClient] = None
        self._services: typing.Optional[AsyncServicesClient] = None
        self._config_map: typing.Optional[AsyncConfigMapClient] = None
        self._volume_mounts: typing.Optional[AsyncVolumeMountsClient] = None
        self._events: typing.Optional[AsyncEventsClient] = None
        self._roles: typing.Optional[AsyncRolesClient] = None
        self._role_bindings: typing.Optional[AsyncRoleBindingsClient] = None
        self._service_accounts: typing.Optional[AsyncServiceAccountsClient] = None
        self._nats: typing.Optional[AsyncNatsClient] = None

    @property
    def controller(self):
        if self._controller is None:
            from .controller.client import AsyncControllerClient

            self._controller = AsyncControllerClient(client_wrapper=self._client_wrapper)
        return self._controller

    @property
    def io_fog(self):
        if self._io_fog is None:
            from .io_fog.client import AsyncIoFogClient

            self._io_fog = AsyncIoFogClient(client_wrapper=self._client_wrapper)
        return self._io_fog

    @property
    def application(self):
        if self._application is None:
            from .application.client import AsyncApplicationClient

            self._application = AsyncApplicationClient(client_wrapper=self._client_wrapper)
        return self._application

    @property
    def cluster(self):
        if self._cluster is None:
            from .cluster.client import AsyncClusterClient

            self._cluster = AsyncClusterClient(client_wrapper=self._client_wrapper)
        return self._cluster

    @property
    def application_template(self):
        if self._application_template is None:
            from .application_template.client import AsyncApplicationTemplateClient

            self._application_template = AsyncApplicationTemplateClient(client_wrapper=self._client_wrapper)
        return self._application_template

    @property
    def catalog(self):
        if self._catalog is None:
            from .catalog.client import AsyncCatalogClient

            self._catalog = AsyncCatalogClient(client_wrapper=self._client_wrapper)
        return self._catalog

    @property
    def microservices(self):
        if self._microservices is None:
            from .microservices.client import AsyncMicroservicesClient

            self._microservices = AsyncMicroservicesClient(client_wrapper=self._client_wrapper)
        return self._microservices

    @property
    def diagnostics(self):
        if self._diagnostics is None:
            from .diagnostics.client import AsyncDiagnosticsClient

            self._diagnostics = AsyncDiagnosticsClient(client_wrapper=self._client_wrapper)
        return self._diagnostics

    @property
    def tunnel(self):
        if self._tunnel is None:
            from .tunnel.client import AsyncTunnelClient

            self._tunnel = AsyncTunnelClient(client_wrapper=self._client_wrapper)
        return self._tunnel

    @property
    def registries(self):
        if self._registries is None:
            from .registries.client import AsyncRegistriesClient

            self._registries = AsyncRegistriesClient(client_wrapper=self._client_wrapper)
        return self._registries

    @property
    def user(self):
        if self._user is None:
            from .user.client import AsyncUserClient

            self._user = AsyncUserClient(client_wrapper=self._client_wrapper)
        return self._user

    @property
    def edge_resource(self):
        if self._edge_resource is None:
            from .edge_resource.client import AsyncEdgeResourceClient

            self._edge_resource = AsyncEdgeResourceClient(client_wrapper=self._client_wrapper)
        return self._edge_resource

    @property
    def secrets(self):
        if self._secrets is None:
            from .secrets.client import AsyncSecretsClient

            self._secrets = AsyncSecretsClient(client_wrapper=self._client_wrapper)
        return self._secrets

    @property
    def certificates(self):
        if self._certificates is None:
            from .certificates.client import AsyncCertificatesClient

            self._certificates = AsyncCertificatesClient(client_wrapper=self._client_wrapper)
        return self._certificates

    @property
    def services(self):
        if self._services is None:
            from .services.client import AsyncServicesClient

            self._services = AsyncServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def config_map(self):
        if self._config_map is None:
            from .config_map.client import AsyncConfigMapClient

            self._config_map = AsyncConfigMapClient(client_wrapper=self._client_wrapper)
        return self._config_map

    @property
    def volume_mounts(self):
        if self._volume_mounts is None:
            from .volume_mounts.client import AsyncVolumeMountsClient

            self._volume_mounts = AsyncVolumeMountsClient(client_wrapper=self._client_wrapper)
        return self._volume_mounts

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import AsyncRolesClient

            self._roles = AsyncRolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def role_bindings(self):
        if self._role_bindings is None:
            from .role_bindings.client import AsyncRoleBindingsClient

            self._role_bindings = AsyncRoleBindingsClient(client_wrapper=self._client_wrapper)
        return self._role_bindings

    @property
    def service_accounts(self):
        if self._service_accounts is None:
            from .service_accounts.client import AsyncServiceAccountsClient

            self._service_accounts = AsyncServiceAccountsClient(client_wrapper=self._client_wrapper)
        return self._service_accounts

    @property
    def nats(self):
        if self._nats is None:
            from .nats.client import AsyncNatsClient

            self._nats = AsyncNatsClient(client_wrapper=self._client_wrapper)
        return self._nats


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
