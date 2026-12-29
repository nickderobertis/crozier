

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .activities.client import ActivitiesClient, AsyncActivitiesClient
    from .albums.client import AlbumsClient, AsyncAlbumsClient
    from .api_keys.client import ApiKeysClient, AsyncApiKeysClient
    from .asset_files.client import AssetFilesClient, AsyncAssetFilesClient
    from .assets.client import AssetsClient, AsyncAssetsClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .authentication_admin.client import AsyncAuthenticationAdminClient, AuthenticationAdminClient
    from .cluster_groups.client import AsyncClusterGroupsClient, ClusterGroupsClient
    from .config_admin.client import AsyncConfigAdminClient, ConfigAdminClient
    from .config_public.client import AsyncConfigPublicClient, ConfigPublicClient
    from .config_user.client import AsyncConfigUserClient, ConfigUserClient
    from .database_backups_admin.client import AsyncDatabaseBackupsAdminClient, DatabaseBackupsAdminClient
    from .download.client import AsyncDownloadClient, DownloadClient
    from .duplicates.client import AsyncDuplicatesClient, DuplicatesClient
    from .faces.client import AsyncFacesClient, FacesClient
    from .jobs.client import AsyncJobsClient, JobsClient
    from .libraries.client import AsyncLibrariesClient, LibrariesClient
    from .maintenance_admin.client import AsyncMaintenanceAdminClient, MaintenanceAdminClient
    from .map_.client import AsyncMapClient, MapClient
    from .memories.client import AsyncMemoriesClient, MemoriesClient
    from .notifications.client import AsyncNotificationsClient, NotificationsClient
    from .notifications_admin.client import AsyncNotificationsAdminClient, NotificationsAdminClient
    from .partners.client import AsyncPartnersClient, PartnersClient
    from .people.client import AsyncPeopleClient, PeopleClient
    from .plugins.client import AsyncPluginsClient, PluginsClient
    from .queues.client import AsyncQueuesClient, QueuesClient
    from .search.client import AsyncSearchClient, SearchClient
    from .server.client import AsyncServerClient, ServerClient
    from .sessions.client import AsyncSessionsClient, SessionsClient
    from .shared_links.client import AsyncSharedLinksClient, SharedLinksClient
    from .stacks.client import AsyncStacksClient, StacksClient
    from .sync.client import AsyncSyncClient, SyncClient
    from .system_config.client import AsyncSystemConfigClient, SystemConfigClient
    from .system_metadata.client import AsyncSystemMetadataClient, SystemMetadataClient
    from .tags.client import AsyncTagsClient, TagsClient
    from .timeline.client import AsyncTimelineClient, TimelineClient
    from .trash.client import AsyncTrashClient, TrashClient
    from .users.client import AsyncUsersClient, UsersClient
    from .users_admin.client import AsyncUsersAdminClient, UsersAdminClient
    from .views.client import AsyncViewsClient, ViewsClient
    from .workflows.client import AsyncWorkflowsClient, WorkflowsClient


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
        self._activities: typing.Optional[ActivitiesClient] = None
        self._authentication_admin: typing.Optional[AuthenticationAdminClient] = None
        self._config_admin: typing.Optional[ConfigAdminClient] = None
        self._database_backups_admin: typing.Optional[DatabaseBackupsAdminClient] = None
        self._maintenance_admin: typing.Optional[MaintenanceAdminClient] = None
        self._notifications_admin: typing.Optional[NotificationsAdminClient] = None
        self._users_admin: typing.Optional[UsersAdminClient] = None
        self._albums: typing.Optional[AlbumsClient] = None
        self._api_keys: typing.Optional[ApiKeysClient] = None
        self._asset_files: typing.Optional[AssetFilesClient] = None
        self._assets: typing.Optional[AssetsClient] = None
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._cluster_groups: typing.Optional[ClusterGroupsClient] = None
        self._config_user: typing.Optional[ConfigUserClient] = None
        self._download: typing.Optional[DownloadClient] = None
        self._duplicates: typing.Optional[DuplicatesClient] = None
        self._faces: typing.Optional[FacesClient] = None
        self._jobs: typing.Optional[JobsClient] = None
        self._libraries: typing.Optional[LibrariesClient] = None
        self._map_: typing.Optional[MapClient] = None
        self._memories: typing.Optional[MemoriesClient] = None
        self._notifications: typing.Optional[NotificationsClient] = None
        self._partners: typing.Optional[PartnersClient] = None
        self._people: typing.Optional[PeopleClient] = None
        self._plugins: typing.Optional[PluginsClient] = None
        self._config_public: typing.Optional[ConfigPublicClient] = None
        self._queues: typing.Optional[QueuesClient] = None
        self._search: typing.Optional[SearchClient] = None
        self._server: typing.Optional[ServerClient] = None
        self._sessions: typing.Optional[SessionsClient] = None
        self._shared_links: typing.Optional[SharedLinksClient] = None
        self._stacks: typing.Optional[StacksClient] = None
        self._sync: typing.Optional[SyncClient] = None
        self._system_config: typing.Optional[SystemConfigClient] = None
        self._system_metadata: typing.Optional[SystemMetadataClient] = None
        self._tags: typing.Optional[TagsClient] = None
        self._timeline: typing.Optional[TimelineClient] = None
        self._trash: typing.Optional[TrashClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._views: typing.Optional[ViewsClient] = None
        self._workflows: typing.Optional[WorkflowsClient] = None

    @property
    def activities(self):
        if self._activities is None:
            from .activities.client import ActivitiesClient

            self._activities = ActivitiesClient(client_wrapper=self._client_wrapper)
        return self._activities

    @property
    def authentication_admin(self):
        if self._authentication_admin is None:
            from .authentication_admin.client import AuthenticationAdminClient

            self._authentication_admin = AuthenticationAdminClient(client_wrapper=self._client_wrapper)
        return self._authentication_admin

    @property
    def config_admin(self):
        if self._config_admin is None:
            from .config_admin.client import ConfigAdminClient

            self._config_admin = ConfigAdminClient(client_wrapper=self._client_wrapper)
        return self._config_admin

    @property
    def database_backups_admin(self):
        if self._database_backups_admin is None:
            from .database_backups_admin.client import DatabaseBackupsAdminClient

            self._database_backups_admin = DatabaseBackupsAdminClient(client_wrapper=self._client_wrapper)
        return self._database_backups_admin

    @property
    def maintenance_admin(self):
        if self._maintenance_admin is None:
            from .maintenance_admin.client import MaintenanceAdminClient

            self._maintenance_admin = MaintenanceAdminClient(client_wrapper=self._client_wrapper)
        return self._maintenance_admin

    @property
    def notifications_admin(self):
        if self._notifications_admin is None:
            from .notifications_admin.client import NotificationsAdminClient

            self._notifications_admin = NotificationsAdminClient(client_wrapper=self._client_wrapper)
        return self._notifications_admin

    @property
    def users_admin(self):
        if self._users_admin is None:
            from .users_admin.client import UsersAdminClient

            self._users_admin = UsersAdminClient(client_wrapper=self._client_wrapper)
        return self._users_admin

    @property
    def albums(self):
        if self._albums is None:
            from .albums.client import AlbumsClient

            self._albums = AlbumsClient(client_wrapper=self._client_wrapper)
        return self._albums

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import ApiKeysClient

            self._api_keys = ApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def asset_files(self):
        if self._asset_files is None:
            from .asset_files.client import AssetFilesClient

            self._asset_files = AssetFilesClient(client_wrapper=self._client_wrapper)
        return self._asset_files

    @property
    def assets(self):
        if self._assets is None:
            from .assets.client import AssetsClient

            self._assets = AssetsClient(client_wrapper=self._client_wrapper)
        return self._assets

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def cluster_groups(self):
        if self._cluster_groups is None:
            from .cluster_groups.client import ClusterGroupsClient

            self._cluster_groups = ClusterGroupsClient(client_wrapper=self._client_wrapper)
        return self._cluster_groups

    @property
    def config_user(self):
        if self._config_user is None:
            from .config_user.client import ConfigUserClient

            self._config_user = ConfigUserClient(client_wrapper=self._client_wrapper)
        return self._config_user

    @property
    def download(self):
        if self._download is None:
            from .download.client import DownloadClient

            self._download = DownloadClient(client_wrapper=self._client_wrapper)
        return self._download

    @property
    def duplicates(self):
        if self._duplicates is None:
            from .duplicates.client import DuplicatesClient

            self._duplicates = DuplicatesClient(client_wrapper=self._client_wrapper)
        return self._duplicates

    @property
    def faces(self):
        if self._faces is None:
            from .faces.client import FacesClient

            self._faces = FacesClient(client_wrapper=self._client_wrapper)
        return self._faces

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import JobsClient

            self._jobs = JobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def libraries(self):
        if self._libraries is None:
            from .libraries.client import LibrariesClient

            self._libraries = LibrariesClient(client_wrapper=self._client_wrapper)
        return self._libraries

    @property
    def map_(self):
        if self._map_ is None:
            from .map_.client import MapClient

            self._map_ = MapClient(client_wrapper=self._client_wrapper)
        return self._map_

    @property
    def memories(self):
        if self._memories is None:
            from .memories.client import MemoriesClient

            self._memories = MemoriesClient(client_wrapper=self._client_wrapper)
        return self._memories

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import NotificationsClient

            self._notifications = NotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def partners(self):
        if self._partners is None:
            from .partners.client import PartnersClient

            self._partners = PartnersClient(client_wrapper=self._client_wrapper)
        return self._partners

    @property
    def people(self):
        if self._people is None:
            from .people.client import PeopleClient

            self._people = PeopleClient(client_wrapper=self._client_wrapper)
        return self._people

    @property
    def plugins(self):
        if self._plugins is None:
            from .plugins.client import PluginsClient

            self._plugins = PluginsClient(client_wrapper=self._client_wrapper)
        return self._plugins

    @property
    def config_public(self):
        if self._config_public is None:
            from .config_public.client import ConfigPublicClient

            self._config_public = ConfigPublicClient(client_wrapper=self._client_wrapper)
        return self._config_public

    @property
    def queues(self):
        if self._queues is None:
            from .queues.client import QueuesClient

            self._queues = QueuesClient(client_wrapper=self._client_wrapper)
        return self._queues

    @property
    def search(self):
        if self._search is None:
            from .search.client import SearchClient

            self._search = SearchClient(client_wrapper=self._client_wrapper)
        return self._search

    @property
    def server(self):
        if self._server is None:
            from .server.client import ServerClient

            self._server = ServerClient(client_wrapper=self._client_wrapper)
        return self._server

    @property
    def sessions(self):
        if self._sessions is None:
            from .sessions.client import SessionsClient

            self._sessions = SessionsClient(client_wrapper=self._client_wrapper)
        return self._sessions

    @property
    def shared_links(self):
        if self._shared_links is None:
            from .shared_links.client import SharedLinksClient

            self._shared_links = SharedLinksClient(client_wrapper=self._client_wrapper)
        return self._shared_links

    @property
    def stacks(self):
        if self._stacks is None:
            from .stacks.client import StacksClient

            self._stacks = StacksClient(client_wrapper=self._client_wrapper)
        return self._stacks

    @property
    def sync(self):
        if self._sync is None:
            from .sync.client import SyncClient

            self._sync = SyncClient(client_wrapper=self._client_wrapper)
        return self._sync

    @property
    def system_config(self):
        if self._system_config is None:
            from .system_config.client import SystemConfigClient

            self._system_config = SystemConfigClient(client_wrapper=self._client_wrapper)
        return self._system_config

    @property
    def system_metadata(self):
        if self._system_metadata is None:
            from .system_metadata.client import SystemMetadataClient

            self._system_metadata = SystemMetadataClient(client_wrapper=self._client_wrapper)
        return self._system_metadata

    @property
    def tags(self):
        if self._tags is None:
            from .tags.client import TagsClient

            self._tags = TagsClient(client_wrapper=self._client_wrapper)
        return self._tags

    @property
    def timeline(self):
        if self._timeline is None:
            from .timeline.client import TimelineClient

            self._timeline = TimelineClient(client_wrapper=self._client_wrapper)
        return self._timeline

    @property
    def trash(self):
        if self._trash is None:
            from .trash.client import TrashClient

            self._trash = TrashClient(client_wrapper=self._client_wrapper)
        return self._trash

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def views(self):
        if self._views is None:
            from .views.client import ViewsClient

            self._views = ViewsClient(client_wrapper=self._client_wrapper)
        return self._views

    @property
    def workflows(self):
        if self._workflows is None:
            from .workflows.client import WorkflowsClient

            self._workflows = WorkflowsClient(client_wrapper=self._client_wrapper)
        return self._workflows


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
        self._activities: typing.Optional[AsyncActivitiesClient] = None
        self._authentication_admin: typing.Optional[AsyncAuthenticationAdminClient] = None
        self._config_admin: typing.Optional[AsyncConfigAdminClient] = None
        self._database_backups_admin: typing.Optional[AsyncDatabaseBackupsAdminClient] = None
        self._maintenance_admin: typing.Optional[AsyncMaintenanceAdminClient] = None
        self._notifications_admin: typing.Optional[AsyncNotificationsAdminClient] = None
        self._users_admin: typing.Optional[AsyncUsersAdminClient] = None
        self._albums: typing.Optional[AsyncAlbumsClient] = None
        self._api_keys: typing.Optional[AsyncApiKeysClient] = None
        self._asset_files: typing.Optional[AsyncAssetFilesClient] = None
        self._assets: typing.Optional[AsyncAssetsClient] = None
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._cluster_groups: typing.Optional[AsyncClusterGroupsClient] = None
        self._config_user: typing.Optional[AsyncConfigUserClient] = None
        self._download: typing.Optional[AsyncDownloadClient] = None
        self._duplicates: typing.Optional[AsyncDuplicatesClient] = None
        self._faces: typing.Optional[AsyncFacesClient] = None
        self._jobs: typing.Optional[AsyncJobsClient] = None
        self._libraries: typing.Optional[AsyncLibrariesClient] = None
        self._map_: typing.Optional[AsyncMapClient] = None
        self._memories: typing.Optional[AsyncMemoriesClient] = None
        self._notifications: typing.Optional[AsyncNotificationsClient] = None
        self._partners: typing.Optional[AsyncPartnersClient] = None
        self._people: typing.Optional[AsyncPeopleClient] = None
        self._plugins: typing.Optional[AsyncPluginsClient] = None
        self._config_public: typing.Optional[AsyncConfigPublicClient] = None
        self._queues: typing.Optional[AsyncQueuesClient] = None
        self._search: typing.Optional[AsyncSearchClient] = None
        self._server: typing.Optional[AsyncServerClient] = None
        self._sessions: typing.Optional[AsyncSessionsClient] = None
        self._shared_links: typing.Optional[AsyncSharedLinksClient] = None
        self._stacks: typing.Optional[AsyncStacksClient] = None
        self._sync: typing.Optional[AsyncSyncClient] = None
        self._system_config: typing.Optional[AsyncSystemConfigClient] = None
        self._system_metadata: typing.Optional[AsyncSystemMetadataClient] = None
        self._tags: typing.Optional[AsyncTagsClient] = None
        self._timeline: typing.Optional[AsyncTimelineClient] = None
        self._trash: typing.Optional[AsyncTrashClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._views: typing.Optional[AsyncViewsClient] = None
        self._workflows: typing.Optional[AsyncWorkflowsClient] = None

    @property
    def activities(self):
        if self._activities is None:
            from .activities.client import AsyncActivitiesClient

            self._activities = AsyncActivitiesClient(client_wrapper=self._client_wrapper)
        return self._activities

    @property
    def authentication_admin(self):
        if self._authentication_admin is None:
            from .authentication_admin.client import AsyncAuthenticationAdminClient

            self._authentication_admin = AsyncAuthenticationAdminClient(client_wrapper=self._client_wrapper)
        return self._authentication_admin

    @property
    def config_admin(self):
        if self._config_admin is None:
            from .config_admin.client import AsyncConfigAdminClient

            self._config_admin = AsyncConfigAdminClient(client_wrapper=self._client_wrapper)
        return self._config_admin

    @property
    def database_backups_admin(self):
        if self._database_backups_admin is None:
            from .database_backups_admin.client import AsyncDatabaseBackupsAdminClient

            self._database_backups_admin = AsyncDatabaseBackupsAdminClient(client_wrapper=self._client_wrapper)
        return self._database_backups_admin

    @property
    def maintenance_admin(self):
        if self._maintenance_admin is None:
            from .maintenance_admin.client import AsyncMaintenanceAdminClient

            self._maintenance_admin = AsyncMaintenanceAdminClient(client_wrapper=self._client_wrapper)
        return self._maintenance_admin

    @property
    def notifications_admin(self):
        if self._notifications_admin is None:
            from .notifications_admin.client import AsyncNotificationsAdminClient

            self._notifications_admin = AsyncNotificationsAdminClient(client_wrapper=self._client_wrapper)
        return self._notifications_admin

    @property
    def users_admin(self):
        if self._users_admin is None:
            from .users_admin.client import AsyncUsersAdminClient

            self._users_admin = AsyncUsersAdminClient(client_wrapper=self._client_wrapper)
        return self._users_admin

    @property
    def albums(self):
        if self._albums is None:
            from .albums.client import AsyncAlbumsClient

            self._albums = AsyncAlbumsClient(client_wrapper=self._client_wrapper)
        return self._albums

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import AsyncApiKeysClient

            self._api_keys = AsyncApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def asset_files(self):
        if self._asset_files is None:
            from .asset_files.client import AsyncAssetFilesClient

            self._asset_files = AsyncAssetFilesClient(client_wrapper=self._client_wrapper)
        return self._asset_files

    @property
    def assets(self):
        if self._assets is None:
            from .assets.client import AsyncAssetsClient

            self._assets = AsyncAssetsClient(client_wrapper=self._client_wrapper)
        return self._assets

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def cluster_groups(self):
        if self._cluster_groups is None:
            from .cluster_groups.client import AsyncClusterGroupsClient

            self._cluster_groups = AsyncClusterGroupsClient(client_wrapper=self._client_wrapper)
        return self._cluster_groups

    @property
    def config_user(self):
        if self._config_user is None:
            from .config_user.client import AsyncConfigUserClient

            self._config_user = AsyncConfigUserClient(client_wrapper=self._client_wrapper)
        return self._config_user

    @property
    def download(self):
        if self._download is None:
            from .download.client import AsyncDownloadClient

            self._download = AsyncDownloadClient(client_wrapper=self._client_wrapper)
        return self._download

    @property
    def duplicates(self):
        if self._duplicates is None:
            from .duplicates.client import AsyncDuplicatesClient

            self._duplicates = AsyncDuplicatesClient(client_wrapper=self._client_wrapper)
        return self._duplicates

    @property
    def faces(self):
        if self._faces is None:
            from .faces.client import AsyncFacesClient

            self._faces = AsyncFacesClient(client_wrapper=self._client_wrapper)
        return self._faces

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import AsyncJobsClient

            self._jobs = AsyncJobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def libraries(self):
        if self._libraries is None:
            from .libraries.client import AsyncLibrariesClient

            self._libraries = AsyncLibrariesClient(client_wrapper=self._client_wrapper)
        return self._libraries

    @property
    def map_(self):
        if self._map_ is None:
            from .map_.client import AsyncMapClient

            self._map_ = AsyncMapClient(client_wrapper=self._client_wrapper)
        return self._map_

    @property
    def memories(self):
        if self._memories is None:
            from .memories.client import AsyncMemoriesClient

            self._memories = AsyncMemoriesClient(client_wrapper=self._client_wrapper)
        return self._memories

    @property
    def notifications(self):
        if self._notifications is None:
            from .notifications.client import AsyncNotificationsClient

            self._notifications = AsyncNotificationsClient(client_wrapper=self._client_wrapper)
        return self._notifications

    @property
    def partners(self):
        if self._partners is None:
            from .partners.client import AsyncPartnersClient

            self._partners = AsyncPartnersClient(client_wrapper=self._client_wrapper)
        return self._partners

    @property
    def people(self):
        if self._people is None:
            from .people.client import AsyncPeopleClient

            self._people = AsyncPeopleClient(client_wrapper=self._client_wrapper)
        return self._people

    @property
    def plugins(self):
        if self._plugins is None:
            from .plugins.client import AsyncPluginsClient

            self._plugins = AsyncPluginsClient(client_wrapper=self._client_wrapper)
        return self._plugins

    @property
    def config_public(self):
        if self._config_public is None:
            from .config_public.client import AsyncConfigPublicClient

            self._config_public = AsyncConfigPublicClient(client_wrapper=self._client_wrapper)
        return self._config_public

    @property
    def queues(self):
        if self._queues is None:
            from .queues.client import AsyncQueuesClient

            self._queues = AsyncQueuesClient(client_wrapper=self._client_wrapper)
        return self._queues

    @property
    def search(self):
        if self._search is None:
            from .search.client import AsyncSearchClient

            self._search = AsyncSearchClient(client_wrapper=self._client_wrapper)
        return self._search

    @property
    def server(self):
        if self._server is None:
            from .server.client import AsyncServerClient

            self._server = AsyncServerClient(client_wrapper=self._client_wrapper)
        return self._server

    @property
    def sessions(self):
        if self._sessions is None:
            from .sessions.client import AsyncSessionsClient

            self._sessions = AsyncSessionsClient(client_wrapper=self._client_wrapper)
        return self._sessions

    @property
    def shared_links(self):
        if self._shared_links is None:
            from .shared_links.client import AsyncSharedLinksClient

            self._shared_links = AsyncSharedLinksClient(client_wrapper=self._client_wrapper)
        return self._shared_links

    @property
    def stacks(self):
        if self._stacks is None:
            from .stacks.client import AsyncStacksClient

            self._stacks = AsyncStacksClient(client_wrapper=self._client_wrapper)
        return self._stacks

    @property
    def sync(self):
        if self._sync is None:
            from .sync.client import AsyncSyncClient

            self._sync = AsyncSyncClient(client_wrapper=self._client_wrapper)
        return self._sync

    @property
    def system_config(self):
        if self._system_config is None:
            from .system_config.client import AsyncSystemConfigClient

            self._system_config = AsyncSystemConfigClient(client_wrapper=self._client_wrapper)
        return self._system_config

    @property
    def system_metadata(self):
        if self._system_metadata is None:
            from .system_metadata.client import AsyncSystemMetadataClient

            self._system_metadata = AsyncSystemMetadataClient(client_wrapper=self._client_wrapper)
        return self._system_metadata

    @property
    def tags(self):
        if self._tags is None:
            from .tags.client import AsyncTagsClient

            self._tags = AsyncTagsClient(client_wrapper=self._client_wrapper)
        return self._tags

    @property
    def timeline(self):
        if self._timeline is None:
            from .timeline.client import AsyncTimelineClient

            self._timeline = AsyncTimelineClient(client_wrapper=self._client_wrapper)
        return self._timeline

    @property
    def trash(self):
        if self._trash is None:
            from .trash.client import AsyncTrashClient

            self._trash = AsyncTrashClient(client_wrapper=self._client_wrapper)
        return self._trash

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def views(self):
        if self._views is None:
            from .views.client import AsyncViewsClient

            self._views = AsyncViewsClient(client_wrapper=self._client_wrapper)
        return self._views

    @property
    def workflows(self):
        if self._workflows is None:
            from .workflows.client import AsyncWorkflowsClient

            self._workflows = AsyncWorkflowsClient(client_wrapper=self._client_wrapper)
        return self._workflows


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
