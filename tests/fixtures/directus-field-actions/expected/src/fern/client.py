

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .activity.client import ActivityClient, AsyncActivityClient
    from .assets.client import AssetsClient, AsyncAssetsClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .collections.client import AsyncCollectionsClient, CollectionsClient
    from .comments.client import AsyncCommentsClient, CommentsClient
    from .extensions.client import AsyncExtensionsClient, ExtensionsClient
    from .fields.client import AsyncFieldsClient, FieldsClient
    from .files.client import AsyncFilesClient, FilesClient
    from .flows.client import AsyncFlowsClient, FlowsClient
    from .folders.client import AsyncFoldersClient, FoldersClient
    from .items.client import AsyncItemsClient, ItemsClient
    from .operations.client import AsyncOperationsClient, OperationsClient
    from .permissions.client import AsyncPermissionsClient, PermissionsClient
    from .presets.client import AsyncPresetsClient, PresetsClient
    from .relations.client import AsyncRelationsClient, RelationsClient
    from .revisions.client import AsyncRevisionsClient, RevisionsClient
    from .roles.client import AsyncRolesClient, RolesClient
    from .schema.client import AsyncSchemaClient, SchemaClient
    from .server.client import AsyncServerClient, ServerClient
    from .settings.client import AsyncSettingsClient, SettingsClient
    from .users.client import AsyncUsersClient, UsersClient
    from .utilities.client import AsyncUtilitiesClient, UtilitiesClient
    from .versions.client import AsyncVersionsClient, VersionsClient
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
        self._assets: typing.Optional[AssetsClient] = None
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._schema: typing.Optional[SchemaClient] = None
        self._server: typing.Optional[ServerClient] = None
        self._utilities: typing.Optional[UtilitiesClient] = None
        self._folders: typing.Optional[FoldersClient] = None
        self._relations: typing.Optional[RelationsClient] = None
        self._files: typing.Optional[FilesClient] = None
        self._fields: typing.Optional[FieldsClient] = None
        self._operations: typing.Optional[OperationsClient] = None
        self._versions: typing.Optional[VersionsClient] = None
        self._revisions: typing.Optional[RevisionsClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._extensions: typing.Optional[ExtensionsClient] = None
        self._webhooks: typing.Optional[WebhooksClient] = None
        self._permissions: typing.Optional[PermissionsClient] = None
        self._collections: typing.Optional[CollectionsClient] = None
        self._flows: typing.Optional[FlowsClient] = None
        self._presets: typing.Optional[PresetsClient] = None
        self._roles: typing.Optional[RolesClient] = None
        self._comments: typing.Optional[CommentsClient] = None
        self._activity: typing.Optional[ActivityClient] = None
        self._items: typing.Optional[ItemsClient] = None
        self._settings: typing.Optional[SettingsClient] = None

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
    def schema(self):
        if self._schema is None:
            from .schema.client import SchemaClient

            self._schema = SchemaClient(client_wrapper=self._client_wrapper)
        return self._schema

    @property
    def server(self):
        if self._server is None:
            from .server.client import ServerClient

            self._server = ServerClient(client_wrapper=self._client_wrapper)
        return self._server

    @property
    def utilities(self):
        if self._utilities is None:
            from .utilities.client import UtilitiesClient

            self._utilities = UtilitiesClient(client_wrapper=self._client_wrapper)
        return self._utilities

    @property
    def folders(self):
        if self._folders is None:
            from .folders.client import FoldersClient

            self._folders = FoldersClient(client_wrapper=self._client_wrapper)
        return self._folders

    @property
    def relations(self):
        if self._relations is None:
            from .relations.client import RelationsClient

            self._relations = RelationsClient(client_wrapper=self._client_wrapper)
        return self._relations

    @property
    def files(self):
        if self._files is None:
            from .files.client import FilesClient

            self._files = FilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def fields(self):
        if self._fields is None:
            from .fields.client import FieldsClient

            self._fields = FieldsClient(client_wrapper=self._client_wrapper)
        return self._fields

    @property
    def operations(self):
        if self._operations is None:
            from .operations.client import OperationsClient

            self._operations = OperationsClient(client_wrapper=self._client_wrapper)
        return self._operations

    @property
    def versions(self):
        if self._versions is None:
            from .versions.client import VersionsClient

            self._versions = VersionsClient(client_wrapper=self._client_wrapper)
        return self._versions

    @property
    def revisions(self):
        if self._revisions is None:
            from .revisions.client import RevisionsClient

            self._revisions = RevisionsClient(client_wrapper=self._client_wrapper)
        return self._revisions

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def extensions(self):
        if self._extensions is None:
            from .extensions.client import ExtensionsClient

            self._extensions = ExtensionsClient(client_wrapper=self._client_wrapper)
        return self._extensions

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            self._webhooks = WebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def permissions(self):
        if self._permissions is None:
            from .permissions.client import PermissionsClient

            self._permissions = PermissionsClient(client_wrapper=self._client_wrapper)
        return self._permissions

    @property
    def collections(self):
        if self._collections is None:
            from .collections.client import CollectionsClient

            self._collections = CollectionsClient(client_wrapper=self._client_wrapper)
        return self._collections

    @property
    def flows(self):
        if self._flows is None:
            from .flows.client import FlowsClient

            self._flows = FlowsClient(client_wrapper=self._client_wrapper)
        return self._flows

    @property
    def presets(self):
        if self._presets is None:
            from .presets.client import PresetsClient

            self._presets = PresetsClient(client_wrapper=self._client_wrapper)
        return self._presets

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import RolesClient

            self._roles = RolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def comments(self):
        if self._comments is None:
            from .comments.client import CommentsClient

            self._comments = CommentsClient(client_wrapper=self._client_wrapper)
        return self._comments

    @property
    def activity(self):
        if self._activity is None:
            from .activity.client import ActivityClient

            self._activity = ActivityClient(client_wrapper=self._client_wrapper)
        return self._activity

    @property
    def items(self):
        if self._items is None:
            from .items.client import ItemsClient

            self._items = ItemsClient(client_wrapper=self._client_wrapper)
        return self._items

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import SettingsClient

            self._settings = SettingsClient(client_wrapper=self._client_wrapper)
        return self._settings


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
        self._assets: typing.Optional[AsyncAssetsClient] = None
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._schema: typing.Optional[AsyncSchemaClient] = None
        self._server: typing.Optional[AsyncServerClient] = None
        self._utilities: typing.Optional[AsyncUtilitiesClient] = None
        self._folders: typing.Optional[AsyncFoldersClient] = None
        self._relations: typing.Optional[AsyncRelationsClient] = None
        self._files: typing.Optional[AsyncFilesClient] = None
        self._fields: typing.Optional[AsyncFieldsClient] = None
        self._operations: typing.Optional[AsyncOperationsClient] = None
        self._versions: typing.Optional[AsyncVersionsClient] = None
        self._revisions: typing.Optional[AsyncRevisionsClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._extensions: typing.Optional[AsyncExtensionsClient] = None
        self._webhooks: typing.Optional[AsyncWebhooksClient] = None
        self._permissions: typing.Optional[AsyncPermissionsClient] = None
        self._collections: typing.Optional[AsyncCollectionsClient] = None
        self._flows: typing.Optional[AsyncFlowsClient] = None
        self._presets: typing.Optional[AsyncPresetsClient] = None
        self._roles: typing.Optional[AsyncRolesClient] = None
        self._comments: typing.Optional[AsyncCommentsClient] = None
        self._activity: typing.Optional[AsyncActivityClient] = None
        self._items: typing.Optional[AsyncItemsClient] = None
        self._settings: typing.Optional[AsyncSettingsClient] = None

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
    def schema(self):
        if self._schema is None:
            from .schema.client import AsyncSchemaClient

            self._schema = AsyncSchemaClient(client_wrapper=self._client_wrapper)
        return self._schema

    @property
    def server(self):
        if self._server is None:
            from .server.client import AsyncServerClient

            self._server = AsyncServerClient(client_wrapper=self._client_wrapper)
        return self._server

    @property
    def utilities(self):
        if self._utilities is None:
            from .utilities.client import AsyncUtilitiesClient

            self._utilities = AsyncUtilitiesClient(client_wrapper=self._client_wrapper)
        return self._utilities

    @property
    def folders(self):
        if self._folders is None:
            from .folders.client import AsyncFoldersClient

            self._folders = AsyncFoldersClient(client_wrapper=self._client_wrapper)
        return self._folders

    @property
    def relations(self):
        if self._relations is None:
            from .relations.client import AsyncRelationsClient

            self._relations = AsyncRelationsClient(client_wrapper=self._client_wrapper)
        return self._relations

    @property
    def files(self):
        if self._files is None:
            from .files.client import AsyncFilesClient

            self._files = AsyncFilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def fields(self):
        if self._fields is None:
            from .fields.client import AsyncFieldsClient

            self._fields = AsyncFieldsClient(client_wrapper=self._client_wrapper)
        return self._fields

    @property
    def operations(self):
        if self._operations is None:
            from .operations.client import AsyncOperationsClient

            self._operations = AsyncOperationsClient(client_wrapper=self._client_wrapper)
        return self._operations

    @property
    def versions(self):
        if self._versions is None:
            from .versions.client import AsyncVersionsClient

            self._versions = AsyncVersionsClient(client_wrapper=self._client_wrapper)
        return self._versions

    @property
    def revisions(self):
        if self._revisions is None:
            from .revisions.client import AsyncRevisionsClient

            self._revisions = AsyncRevisionsClient(client_wrapper=self._client_wrapper)
        return self._revisions

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def extensions(self):
        if self._extensions is None:
            from .extensions.client import AsyncExtensionsClient

            self._extensions = AsyncExtensionsClient(client_wrapper=self._client_wrapper)
        return self._extensions

    @property
    def webhooks(self):
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            self._webhooks = AsyncWebhooksClient(client_wrapper=self._client_wrapper)
        return self._webhooks

    @property
    def permissions(self):
        if self._permissions is None:
            from .permissions.client import AsyncPermissionsClient

            self._permissions = AsyncPermissionsClient(client_wrapper=self._client_wrapper)
        return self._permissions

    @property
    def collections(self):
        if self._collections is None:
            from .collections.client import AsyncCollectionsClient

            self._collections = AsyncCollectionsClient(client_wrapper=self._client_wrapper)
        return self._collections

    @property
    def flows(self):
        if self._flows is None:
            from .flows.client import AsyncFlowsClient

            self._flows = AsyncFlowsClient(client_wrapper=self._client_wrapper)
        return self._flows

    @property
    def presets(self):
        if self._presets is None:
            from .presets.client import AsyncPresetsClient

            self._presets = AsyncPresetsClient(client_wrapper=self._client_wrapper)
        return self._presets

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import AsyncRolesClient

            self._roles = AsyncRolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def comments(self):
        if self._comments is None:
            from .comments.client import AsyncCommentsClient

            self._comments = AsyncCommentsClient(client_wrapper=self._client_wrapper)
        return self._comments

    @property
    def activity(self):
        if self._activity is None:
            from .activity.client import AsyncActivityClient

            self._activity = AsyncActivityClient(client_wrapper=self._client_wrapper)
        return self._activity

    @property
    def items(self):
        if self._items is None:
            from .items.client import AsyncItemsClient

            self._items = AsyncItemsClient(client_wrapper=self._client_wrapper)
        return self._items

    @property
    def settings(self):
        if self._settings is None:
            from .settings.client import AsyncSettingsClient

            self._settings = AsyncSettingsClient(client_wrapper=self._client_wrapper)
        return self._settings


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
