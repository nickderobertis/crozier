

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.admin_api_key import AdminApiKey
from .types.admin_api_keys_delete_response import AdminApiKeysDeleteResponse
from .types.admin_api_keys_list_request_order import AdminApiKeysListRequestOrder
from .types.api_key_list import ApiKeyList

if typing.TYPE_CHECKING:
    from .assistants.client import AssistantsClient, AsyncAssistantsClient
    from .audio.client import AsyncAudioClient, AudioClient
    from .audit_logs.client import AsyncAuditLogsClient, AuditLogsClient
    from .batch.client import AsyncBatchClient, BatchClient
    from .chat.client import AsyncChatClient, ChatClient
    from .completions.client import AsyncCompletionsClient, CompletionsClient
    from .embeddings.client import AsyncEmbeddingsClient, EmbeddingsClient
    from .files.client import AsyncFilesClient, FilesClient
    from .fine_tuning.client import AsyncFineTuningClient, FineTuningClient
    from .images.client import AsyncImagesClient, ImagesClient
    from .invites.client import AsyncInvitesClient, InvitesClient
    from .models.client import AsyncModelsClient, ModelsClient
    from .moderations.client import AsyncModerationsClient, ModerationsClient
    from .projects.client import AsyncProjectsClient, ProjectsClient
    from .realtime.client import AsyncRealtimeClient, RealtimeClient
    from .uploads.client import AsyncUploadsClient, UploadsClient
    from .usage.client import AsyncUsageClient, UsageClient
    from .users.client import AsyncUsersClient, UsersClient
    from .vector_stores.client import AsyncVectorStoresClient, VectorStoresClient

OMIT = typing.cast(typing.Any, ...)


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



    token : typing.Union[str, typing.Callable[[], str]]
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
        token: typing.Union[str, typing.Callable[[], str]],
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
        self._assistants: typing.Optional[AssistantsClient] = None
        self._audio: typing.Optional[AudioClient] = None
        self._batch: typing.Optional[BatchClient] = None
        self._chat: typing.Optional[ChatClient] = None
        self._completions: typing.Optional[CompletionsClient] = None
        self._embeddings: typing.Optional[EmbeddingsClient] = None
        self._files: typing.Optional[FilesClient] = None
        self._fine_tuning: typing.Optional[FineTuningClient] = None
        self._images: typing.Optional[ImagesClient] = None
        self._models: typing.Optional[ModelsClient] = None
        self._moderations: typing.Optional[ModerationsClient] = None
        self._audit_logs: typing.Optional[AuditLogsClient] = None
        self._usage: typing.Optional[UsageClient] = None
        self._invites: typing.Optional[InvitesClient] = None
        self._projects: typing.Optional[ProjectsClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._realtime: typing.Optional[RealtimeClient] = None
        self._uploads: typing.Optional[UploadsClient] = None
        self._vector_stores: typing.Optional[VectorStoresClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def admin_api_keys_list(
        self,
        *,
        after: typing.Optional[str] = None,
        order: typing.Optional[AdminApiKeysListRequestOrder] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyList:
        """
        Retrieve a paginated list of organization admin API keys.

        Parameters
        ----------
        after : typing.Optional[str]
            Return keys with IDs that come after this ID in the pagination order.

        order : typing.Optional[AdminApiKeysListRequestOrder]
            Order results by creation time, ascending or descending.

        limit : typing.Optional[int]
            Maximum number of keys to return.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyList
            A list of organization API keys.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin_api_keys_list()
        """
        _response = self._raw_client.admin_api_keys_list(
            after=after, order=order, limit=limit, request_options=request_options
        )
        return _response.data

    def admin_api_keys_create(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminApiKey:
        """
        Create a new admin-level API key for the organization.

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminApiKey
            The newly created admin API key.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin_api_keys_create(
            name="New Admin Key",
        )
        """
        _response = self._raw_client.admin_api_keys_create(name=name, request_options=request_options)
        return _response.data

    def admin_api_keys_get(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminApiKey:
        """
        Get details for a specific organization API key by its ID.

        Parameters
        ----------
        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminApiKey
            Details of the requested API key.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin_api_keys_get(
            key_id="key_id",
        )
        """
        _response = self._raw_client.admin_api_keys_get(key_id, request_options=request_options)
        return _response.data

    def admin_api_keys_delete(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminApiKeysDeleteResponse:
        """
        Delete the specified admin API key.

        Parameters
        ----------
        key_id : str
            The ID of the API key to be deleted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminApiKeysDeleteResponse
            Confirmation that the API key was deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.admin_api_keys_delete(
            key_id="key_id",
        )
        """
        _response = self._raw_client.admin_api_keys_delete(key_id, request_options=request_options)
        return _response.data

    @property
    def assistants(self):
        if self._assistants is None:
            from .assistants.client import AssistantsClient

            self._assistants = AssistantsClient(client_wrapper=self._client_wrapper)
        return self._assistants

    @property
    def audio(self):
        if self._audio is None:
            from .audio.client import AudioClient

            self._audio = AudioClient(client_wrapper=self._client_wrapper)
        return self._audio

    @property
    def batch(self):
        if self._batch is None:
            from .batch.client import BatchClient

            self._batch = BatchClient(client_wrapper=self._client_wrapper)
        return self._batch

    @property
    def chat(self):
        if self._chat is None:
            from .chat.client import ChatClient

            self._chat = ChatClient(client_wrapper=self._client_wrapper)
        return self._chat

    @property
    def completions(self):
        if self._completions is None:
            from .completions.client import CompletionsClient

            self._completions = CompletionsClient(client_wrapper=self._client_wrapper)
        return self._completions

    @property
    def embeddings(self):
        if self._embeddings is None:
            from .embeddings.client import EmbeddingsClient

            self._embeddings = EmbeddingsClient(client_wrapper=self._client_wrapper)
        return self._embeddings

    @property
    def files(self):
        if self._files is None:
            from .files.client import FilesClient

            self._files = FilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def fine_tuning(self):
        if self._fine_tuning is None:
            from .fine_tuning.client import FineTuningClient

            self._fine_tuning = FineTuningClient(client_wrapper=self._client_wrapper)
        return self._fine_tuning

    @property
    def images(self):
        if self._images is None:
            from .images.client import ImagesClient

            self._images = ImagesClient(client_wrapper=self._client_wrapper)
        return self._images

    @property
    def models(self):
        if self._models is None:
            from .models.client import ModelsClient

            self._models = ModelsClient(client_wrapper=self._client_wrapper)
        return self._models

    @property
    def moderations(self):
        if self._moderations is None:
            from .moderations.client import ModerationsClient

            self._moderations = ModerationsClient(client_wrapper=self._client_wrapper)
        return self._moderations

    @property
    def audit_logs(self):
        if self._audit_logs is None:
            from .audit_logs.client import AuditLogsClient

            self._audit_logs = AuditLogsClient(client_wrapper=self._client_wrapper)
        return self._audit_logs

    @property
    def usage(self):
        if self._usage is None:
            from .usage.client import UsageClient

            self._usage = UsageClient(client_wrapper=self._client_wrapper)
        return self._usage

    @property
    def invites(self):
        if self._invites is None:
            from .invites.client import InvitesClient

            self._invites = InvitesClient(client_wrapper=self._client_wrapper)
        return self._invites

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import ProjectsClient

            self._projects = ProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def realtime(self):
        if self._realtime is None:
            from .realtime.client import RealtimeClient

            self._realtime = RealtimeClient(client_wrapper=self._client_wrapper)
        return self._realtime

    @property
    def uploads(self):
        if self._uploads is None:
            from .uploads.client import UploadsClient

            self._uploads = UploadsClient(client_wrapper=self._client_wrapper)
        return self._uploads

    @property
    def vector_stores(self):
        if self._vector_stores is None:
            from .vector_stores.client import VectorStoresClient

            self._vector_stores = VectorStoresClient(client_wrapper=self._client_wrapper)
        return self._vector_stores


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



    token : typing.Union[str, typing.Callable[[], str]]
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
        token: typing.Union[str, typing.Callable[[], str]],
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
        self._assistants: typing.Optional[AsyncAssistantsClient] = None
        self._audio: typing.Optional[AsyncAudioClient] = None
        self._batch: typing.Optional[AsyncBatchClient] = None
        self._chat: typing.Optional[AsyncChatClient] = None
        self._completions: typing.Optional[AsyncCompletionsClient] = None
        self._embeddings: typing.Optional[AsyncEmbeddingsClient] = None
        self._files: typing.Optional[AsyncFilesClient] = None
        self._fine_tuning: typing.Optional[AsyncFineTuningClient] = None
        self._images: typing.Optional[AsyncImagesClient] = None
        self._models: typing.Optional[AsyncModelsClient] = None
        self._moderations: typing.Optional[AsyncModerationsClient] = None
        self._audit_logs: typing.Optional[AsyncAuditLogsClient] = None
        self._usage: typing.Optional[AsyncUsageClient] = None
        self._invites: typing.Optional[AsyncInvitesClient] = None
        self._projects: typing.Optional[AsyncProjectsClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._realtime: typing.Optional[AsyncRealtimeClient] = None
        self._uploads: typing.Optional[AsyncUploadsClient] = None
        self._vector_stores: typing.Optional[AsyncVectorStoresClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def admin_api_keys_list(
        self,
        *,
        after: typing.Optional[str] = None,
        order: typing.Optional[AdminApiKeysListRequestOrder] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyList:
        """
        Retrieve a paginated list of organization admin API keys.

        Parameters
        ----------
        after : typing.Optional[str]
            Return keys with IDs that come after this ID in the pagination order.

        order : typing.Optional[AdminApiKeysListRequestOrder]
            Order results by creation time, ascending or descending.

        limit : typing.Optional[int]
            Maximum number of keys to return.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyList
            A list of organization API keys.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin_api_keys_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_api_keys_list(
            after=after, order=order, limit=limit, request_options=request_options
        )
        return _response.data

    async def admin_api_keys_create(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminApiKey:
        """
        Create a new admin-level API key for the organization.

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminApiKey
            The newly created admin API key.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin_api_keys_create(
                name="New Admin Key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_api_keys_create(name=name, request_options=request_options)
        return _response.data

    async def admin_api_keys_get(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminApiKey:
        """
        Get details for a specific organization API key by its ID.

        Parameters
        ----------
        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminApiKey
            Details of the requested API key.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin_api_keys_get(
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_api_keys_get(key_id, request_options=request_options)
        return _response.data

    async def admin_api_keys_delete(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminApiKeysDeleteResponse:
        """
        Delete the specified admin API key.

        Parameters
        ----------
        key_id : str
            The ID of the API key to be deleted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminApiKeysDeleteResponse
            Confirmation that the API key was deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.admin_api_keys_delete(
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.admin_api_keys_delete(key_id, request_options=request_options)
        return _response.data

    @property
    def assistants(self):
        if self._assistants is None:
            from .assistants.client import AsyncAssistantsClient

            self._assistants = AsyncAssistantsClient(client_wrapper=self._client_wrapper)
        return self._assistants

    @property
    def audio(self):
        if self._audio is None:
            from .audio.client import AsyncAudioClient

            self._audio = AsyncAudioClient(client_wrapper=self._client_wrapper)
        return self._audio

    @property
    def batch(self):
        if self._batch is None:
            from .batch.client import AsyncBatchClient

            self._batch = AsyncBatchClient(client_wrapper=self._client_wrapper)
        return self._batch

    @property
    def chat(self):
        if self._chat is None:
            from .chat.client import AsyncChatClient

            self._chat = AsyncChatClient(client_wrapper=self._client_wrapper)
        return self._chat

    @property
    def completions(self):
        if self._completions is None:
            from .completions.client import AsyncCompletionsClient

            self._completions = AsyncCompletionsClient(client_wrapper=self._client_wrapper)
        return self._completions

    @property
    def embeddings(self):
        if self._embeddings is None:
            from .embeddings.client import AsyncEmbeddingsClient

            self._embeddings = AsyncEmbeddingsClient(client_wrapper=self._client_wrapper)
        return self._embeddings

    @property
    def files(self):
        if self._files is None:
            from .files.client import AsyncFilesClient

            self._files = AsyncFilesClient(client_wrapper=self._client_wrapper)
        return self._files

    @property
    def fine_tuning(self):
        if self._fine_tuning is None:
            from .fine_tuning.client import AsyncFineTuningClient

            self._fine_tuning = AsyncFineTuningClient(client_wrapper=self._client_wrapper)
        return self._fine_tuning

    @property
    def images(self):
        if self._images is None:
            from .images.client import AsyncImagesClient

            self._images = AsyncImagesClient(client_wrapper=self._client_wrapper)
        return self._images

    @property
    def models(self):
        if self._models is None:
            from .models.client import AsyncModelsClient

            self._models = AsyncModelsClient(client_wrapper=self._client_wrapper)
        return self._models

    @property
    def moderations(self):
        if self._moderations is None:
            from .moderations.client import AsyncModerationsClient

            self._moderations = AsyncModerationsClient(client_wrapper=self._client_wrapper)
        return self._moderations

    @property
    def audit_logs(self):
        if self._audit_logs is None:
            from .audit_logs.client import AsyncAuditLogsClient

            self._audit_logs = AsyncAuditLogsClient(client_wrapper=self._client_wrapper)
        return self._audit_logs

    @property
    def usage(self):
        if self._usage is None:
            from .usage.client import AsyncUsageClient

            self._usage = AsyncUsageClient(client_wrapper=self._client_wrapper)
        return self._usage

    @property
    def invites(self):
        if self._invites is None:
            from .invites.client import AsyncInvitesClient

            self._invites = AsyncInvitesClient(client_wrapper=self._client_wrapper)
        return self._invites

    @property
    def projects(self):
        if self._projects is None:
            from .projects.client import AsyncProjectsClient

            self._projects = AsyncProjectsClient(client_wrapper=self._client_wrapper)
        return self._projects

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def realtime(self):
        if self._realtime is None:
            from .realtime.client import AsyncRealtimeClient

            self._realtime = AsyncRealtimeClient(client_wrapper=self._client_wrapper)
        return self._realtime

    @property
    def uploads(self):
        if self._uploads is None:
            from .uploads.client import AsyncUploadsClient

            self._uploads = AsyncUploadsClient(client_wrapper=self._client_wrapper)
        return self._uploads

    @property
    def vector_stores(self):
        if self._vector_stores is None:
            from .vector_stores.client import AsyncVectorStoresClient

            self._vector_stores = AsyncVectorStoresClient(client_wrapper=self._client_wrapper)
        return self._vector_stores


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
