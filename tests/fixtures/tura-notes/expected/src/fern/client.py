

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.application_acknowledgment import ApplicationAcknowledgment
from .types.create_note_request_if_none_match import CreateNoteRequestIfNoneMatch
from .types.deleted import Deleted
from .types.health import Health
from .types.list_notes_response import ListNotesResponse
from .types.moved import Moved
from .types.note import Note
from .types.publish_sync_revision_response import PublishSyncRevisionResponse
from .types.search import Search
from .types.sync_attachment import SyncAttachment
from .types.sync_branch import SyncBranch
from .types.sync_capacity import SyncCapacity
from .types.sync_device import SyncDevice
from .types.sync_devices_response import SyncDevicesResponse
from .types.sync_page import SyncPage
from .types.sync_publication import SyncPublication
from .types.sync_revision import SyncRevision
from .types.workspaces import Workspaces
from .types.write import Write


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

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def health(self, *, request_options: typing.Optional[RequestOptions] = None) -> Health:
        """
        Liveness only; no version or data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.health()
        """
        _response = self._raw_client.health(request_options=request_options)
        return _response.data

    def openapi(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, typing.Any]:
        """
        Authenticated OpenAPI contract.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.openapi()
        """
        _response = self._raw_client.openapi(request_options=request_options)
        return _response.data

    def workspaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> Workspaces:
        """
        Only the credential workspace; no host filesystem paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspaces
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workspaces()
        """
        _response = self._raw_client.workspaces(request_options=request_options)
        return _response.data

    def list_notes(
        self,
        workspace: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[int] = None,
        detail: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListNotesResponse:
        """
        Requires read. Sorted authorized paths only. With detail=true, each note is listed with its size and ETag.

        Parameters
        ----------
        workspace : str

        limit : typing.Optional[int]

        cursor : typing.Optional[int]
            Offset in current authorized results. Follow next_cursor; concurrent edits can shift pages.

        detail : typing.Optional[bool]
            true lists {path, size, etag} per note (DetailedPage) so a client can compare content without reading every note. Refused on any other route.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListNotesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_notes(
            workspace="workspace",
        )
        """
        _response = self._raw_client.list_notes(
            workspace, limit=limit, cursor=cursor, detail=detail, request_options=request_options
        )
        return _response.data

    def create_note(
        self,
        workspace: str,
        *,
        if_none_match: CreateNoteRequestIfNoneMatch,
        path: str,
        text: str,
        parents: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Requires create. Exclusive creation; the parent directory must exist unless parents is true.

        Parameters
        ----------
        workspace : str

        if_none_match : CreateNoteRequestIfNoneMatch

        path : str
            Workspace-relative Markdown path; slash-separated.

        text : str

        parents : typing.Optional[bool]
            Create missing folders above the note, under the same scope, hidden-name and portable-name rules as the note.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Success

        Examples
        --------
        from fern import CreateNoteRequestIfNoneMatch, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.create_note(
            workspace="workspace",
            if_none_match=CreateNoteRequestIfNoneMatch.ALL,
            path="path",
            text="text",
        )
        """
        _response = self._raw_client.create_note(
            workspace,
            if_none_match=if_none_match,
            path=path,
            text=text,
            parents=parents,
            request_options=request_options,
        )
        return _response.data

    def read_note(self, workspace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None) -> Note:
        """
        Requires read. Unsupported encodings return read_only and an empty text.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.read_note(
            workspace="workspace",
            path="path",
        )
        """
        _response = self._raw_client.read_note(workspace, path, request_options=request_options)
        return _response.data

    def update_note(
        self,
        workspace: str,
        path: str,
        *,
        if_match: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Write:
        """
        Requires update. Preserves original BOM and line ending policy.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        text : str
            UTF-8 text, at most 8 MiB in bytes; JSON body at most 16 MiB. PATCH appends this text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Write
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_note(
            workspace="workspace",
            path="path",
            if_match="If-Match",
            text="text",
        )
        """
        _response = self._raw_client.update_note(
            workspace, path, if_match=if_match, text=text, request_options=request_options
        )
        return _response.data

    def delete_note(
        self, workspace: str, path: str, *, if_match: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Deleted:
        """
        Requires delete. Outcome explicitly distinguishes trash from permanent removal.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deleted
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.delete_note(
            workspace="workspace",
            path="path",
            if_match="If-Match",
        )
        """
        _response = self._raw_client.delete_note(workspace, path, if_match=if_match, request_options=request_options)
        return _response.data

    def append_note(
        self,
        workspace: str,
        path: str,
        *,
        if_match: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Write:
        """
        Requires update. Durable retry deduplication by note identity, revision and identical appended text.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        text : str
            UTF-8 text, at most 8 MiB in bytes; JSON body at most 16 MiB. PATCH appends this text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Write
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.append_note(
            workspace="workspace",
            path="path",
            if_match="If-Match",
            text="text",
        )
        """
        _response = self._raw_client.append_note(
            workspace, path, if_match=if_match, text=text, request_options=request_options
        )
        return _response.data

    def move_note(
        self,
        workspace: str,
        *,
        if_match: str,
        from_: str,
        to: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Moved:
        """
        Requires move on both paths; never overwrites destination. Links are not rewritten. GET destination for its current ETag.

        Parameters
        ----------
        workspace : str

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        from_ : str

        to : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Moved
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.move_note(
            workspace="workspace",
            if_match="If-Match",
            from_="from",
            to="to",
        )
        """
        _response = self._raw_client.move_note(
            workspace, if_match=if_match, from_=from_, to=to, request_options=request_options
        )
        return _response.data

    def search_notes(
        self,
        workspace: str,
        *,
        q: str,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Search:
        """
        Requires search. Literal saved-content search within scope; does not search drafts.

        Parameters
        ----------
        workspace : str

        q : str

        limit : typing.Optional[int]

        cursor : typing.Optional[int]
            Offset in current authorized results. Follow next_cursor; concurrent edits can shift pages.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Search
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search_notes(
            workspace="workspace",
            q="q",
        )
        """
        _response = self._raw_client.search_notes(
            workspace, q=q, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    def sync_revisions(
        self,
        workspace: str,
        *,
        cursor: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPage:
        """
        Read-only incremental metadata inventory, requiring Read. First use creates a private empty inbox UUID. Cursor counts append-log entries, including filtered entries; retain next_cursor even on an empty page. limit bounds scanned entries. Fetch bytes separately. Histories containing any out-of-scope or hidden path are omitted in full. No snapshot isolation, no application acknowledgment and no source files changed. Restart cursor at zero when repairing from an older server backup.

        Parameters
        ----------
        workspace : str

        cursor : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPage
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sync_revisions(
            workspace="workspace",
        )
        """
        _response = self._raw_client.sync_revisions(
            workspace, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    def publish_sync_revision(
        self,
        workspace_: str,
        *,
        workspace: str,
        revision: SyncRevision,
        expected: typing.Optional[str] = OMIT,
        content_base64: typing.Optional[str] = OMIT,
        branches: typing.Optional[typing.Sequence[SyncBranch]] = OMIT,
        history: typing.Optional[typing.Sequence[SyncRevision]] = OMIT,
        attachments: typing.Optional[typing.Sequence[SyncAttachment]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishSyncRevisionResponse:
        """
        Store one revision and its exact bytes atomically. Requires Read plus Create for genesis/resurrection, Update for a live successor, Move for a changed path, Delete for a tombstone. Review writes remain under proposals, including parent paths. Parents must already exist or be retained in the optional bounded branches envelope. Imported history requires authorization for each edge and is accepted only with its explicit two-parent resolution; only the resolution advances the head. Head conflicts return 409; the device retains its conflicting revision locally. Exact retries of accepted publication UUIDs succeed without rewinding heads, including a pre-prune retry after the operator has compacted acknowledged branch payloads. Response acknowledges inbox storage only, never source application. Limits per workspace: 10,000 revisions, 32 MiB cumulative decoded content and 64 MiB serialized state. Pruning is an offline operator action, never an HTTP permission.

        Parameters
        ----------
        workspace_ : str

        workspace : str
            Inbox UUID returned by the metadata page.

        revision : SyncRevision

        expected : typing.Optional[str]
            Observed current head, or null for a new note. Mismatch is 409.

        content_base64 : typing.Optional[str]
            Canonical standard base64 of up to 8 MiB. Null exactly when revision.content is null.

        branches : typing.Optional[typing.Sequence[SyncBranch]]
            Optional divergent history in parent-before-child order. Only accepted atomically with a two-parent resolution consuming the observed expected head. Total decoded bytes including result are limited to 8 MiB. Omitted for linear publications.

        history : typing.Optional[typing.Sequence[SyncRevision]]
            Metadata retained when an offline operator prune removes acknowledged divergent branch payloads. Clients preserve it to validate ancestry. Publishers cannot introduce this field. The combined branches and history count is limited to 20.

        attachments : typing.Optional[typing.Sequence[SyncAttachment]]
            Optional referenced local binary files. Paths are workspace-relative, scoped and unique. Combined note, attachment and branch bytes must fit 8 MiB. Tombstones cannot contain attachments. Publishing requires create and update permission.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishSyncRevisionResponse
            Success

        Examples
        --------
        from fern import FernApi, SyncRevision

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.publish_sync_revision(
            workspace_="workspace",
            workspace="workspace",
            revision=SyncRevision(
                id="id",
                note="note",
                parents=["parents"],
                device="device",
                path="path",
            ),
        )
        """
        _response = self._raw_client.publish_sync_revision(
            workspace_,
            workspace=workspace,
            revision=revision,
            expected=expected,
            content_base64=content_base64,
            branches=branches,
            history=history,
            attachments=attachments,
            request_options=request_options,
        )
        return _response.data

    def sync_capacity(self, workspace: str, *, request_options: typing.Optional[RequestOptions] = None) -> SyncCapacity:
        """
        How full this workspace's sync inbox is against the server's limits, requiring Read. Decoded content bytes and revisions, each with its ceiling. Nothing is purged automatically; a client should warn from 80% and not wait for the 507 that refuses a publication at 100%. Servers before 1.8.42 answer 404.

        Parameters
        ----------
        workspace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncCapacity
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sync_capacity(
            workspace="workspace",
        )
        """
        _response = self._raw_client.sync_capacity(workspace, request_options=request_options)
        return _response.data

    def fetch_sync_revision(
        self, workspace: str, revision: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncPublication:
        """
        Fetch original bytes for an authorized immutable revision. Requires Read and visibility of the note entire history. UUID knowledge never grants access.

        Parameters
        ----------
        workspace : str

        revision : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPublication
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.fetch_sync_revision(
            workspace="workspace",
            revision="revision",
        )
        """
        _response = self._raw_client.fetch_sync_revision(workspace, revision, request_options=request_options)
        return _response.data

    def acknowledge_sync_application(
        self,
        workspace_: str,
        *,
        workspace: str,
        device: str,
        revision: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationAcknowledgment:
        """
        Report one durable historical device application receipt. Requires Read and visibility of the entire note history. Workspace UUID must match; device UUID must be non-nil and is bound to the first authenticated credential that acknowledges it. A different credential cannot reuse that device. Exact retries are idempotent; backward acknowledgments are refused. At most 1024 devices. No source writes, retention or pruning is authorized. Response echoes the validated request only after atomic persistence.

        Parameters
        ----------
        workspace_ : str

        workspace : str

        device : str

        revision : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationAcknowledgment
            Historical device receipt persisted; echoed request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.acknowledge_sync_application(
            workspace_="workspace",
            workspace="workspace",
            device="device",
            revision="revision",
        )
        """
        _response = self._raw_client.acknowledge_sync_application(
            workspace_, workspace=workspace, device=device, revision=revision, request_options=request_options
        )
        return _response.data

    def sync_devices(
        self, workspace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncDevicesResponse:
        """
        The sync devices of this workspace, requiring Devices (ADR-096): each device, the label of the credential that owns it, the application receipts it holds, whether that credential is revoked, and whether it is the caller's own. Servers before 1.8.66 answer 404.

        Parameters
        ----------
        workspace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncDevicesResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sync_devices(
            workspace="workspace",
        )
        """
        _response = self._raw_client.sync_devices(workspace, request_options=request_options)
        return _response.data

    def sync_device_revoke(
        self, workspace: str, device: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncDevice:
        """
        Revoke the credential that owns another sync device of this workspace, requiring Devices (ADR-096). The caller's own device is refused with 409; revoking an already revoked credential answers the same row. Nothing is deleted: the device's receipts stay until the operator retires it on the host. Audited as sync_device_revoke with the device as target.

        Parameters
        ----------
        workspace : str

        device : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncDevice
            The device, now revoked

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.sync_device_revoke(
            workspace="workspace",
            device="device",
        )
        """
        _response = self._raw_client.sync_device_revoke(workspace, device, request_options=request_options)
        return _response.data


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

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def health(self, *, request_options: typing.Optional[RequestOptions] = None) -> Health:
        """
        Liveness only; no version or data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.health()


        asyncio.run(main())
        """
        _response = await self._raw_client.health(request_options=request_options)
        return _response.data

    async def openapi(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, typing.Any]:
        """
        Authenticated OpenAPI contract.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.openapi()


        asyncio.run(main())
        """
        _response = await self._raw_client.openapi(request_options=request_options)
        return _response.data

    async def workspaces(self, *, request_options: typing.Optional[RequestOptions] = None) -> Workspaces:
        """
        Only the credential workspace; no host filesystem paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workspaces
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workspaces()


        asyncio.run(main())
        """
        _response = await self._raw_client.workspaces(request_options=request_options)
        return _response.data

    async def list_notes(
        self,
        workspace: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[int] = None,
        detail: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListNotesResponse:
        """
        Requires read. Sorted authorized paths only. With detail=true, each note is listed with its size and ETag.

        Parameters
        ----------
        workspace : str

        limit : typing.Optional[int]

        cursor : typing.Optional[int]
            Offset in current authorized results. Follow next_cursor; concurrent edits can shift pages.

        detail : typing.Optional[bool]
            true lists {path, size, etag} per note (DetailedPage) so a client can compare content without reading every note. Refused on any other route.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListNotesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_notes(
                workspace="workspace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_notes(
            workspace, limit=limit, cursor=cursor, detail=detail, request_options=request_options
        )
        return _response.data

    async def create_note(
        self,
        workspace: str,
        *,
        if_none_match: CreateNoteRequestIfNoneMatch,
        path: str,
        text: str,
        parents: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Note:
        """
        Requires create. Exclusive creation; the parent directory must exist unless parents is true.

        Parameters
        ----------
        workspace : str

        if_none_match : CreateNoteRequestIfNoneMatch

        path : str
            Workspace-relative Markdown path; slash-separated.

        text : str

        parents : typing.Optional[bool]
            Create missing folders above the note, under the same scope, hidden-name and portable-name rules as the note.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CreateNoteRequestIfNoneMatch

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.create_note(
                workspace="workspace",
                if_none_match=CreateNoteRequestIfNoneMatch.ALL,
                path="path",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_note(
            workspace,
            if_none_match=if_none_match,
            path=path,
            text=text,
            parents=parents,
            request_options=request_options,
        )
        return _response.data

    async def read_note(
        self, workspace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Note:
        """
        Requires read. Unsupported encodings return read_only and an empty text.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Note
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.read_note(
                workspace="workspace",
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_note(workspace, path, request_options=request_options)
        return _response.data

    async def update_note(
        self,
        workspace: str,
        path: str,
        *,
        if_match: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Write:
        """
        Requires update. Preserves original BOM and line ending policy.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        text : str
            UTF-8 text, at most 8 MiB in bytes; JSON body at most 16 MiB. PATCH appends this text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Write
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_note(
                workspace="workspace",
                path="path",
                if_match="If-Match",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_note(
            workspace, path, if_match=if_match, text=text, request_options=request_options
        )
        return _response.data

    async def delete_note(
        self, workspace: str, path: str, *, if_match: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Deleted:
        """
        Requires delete. Outcome explicitly distinguishes trash from permanent removal.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Deleted
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.delete_note(
                workspace="workspace",
                path="path",
                if_match="If-Match",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_note(
            workspace, path, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def append_note(
        self,
        workspace: str,
        path: str,
        *,
        if_match: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Write:
        """
        Requires update. Durable retry deduplication by note identity, revision and identical appended text.

        Parameters
        ----------
        workspace : str

        path : str
            Workspace-relative Markdown path, including subfolders. Encode special characters; do not use note IDs.

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        text : str
            UTF-8 text, at most 8 MiB in bytes; JSON body at most 16 MiB. PATCH appends this text.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Write
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.append_note(
                workspace="workspace",
                path="path",
                if_match="If-Match",
                text="text",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.append_note(
            workspace, path, if_match=if_match, text=text, request_options=request_options
        )
        return _response.data

    async def move_note(
        self,
        workspace: str,
        *,
        if_match: str,
        from_: str,
        to: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Moved:
        """
        Requires move on both paths; never overwrites destination. Links are not rewritten. GET destination for its current ETag.

        Parameters
        ----------
        workspace : str

        if_match : str
            Copy the exact quoted ETag returned by GET or the previous write. Weak tags, lists and * are not accepted. Append retries reuse the same ETag and text.

        from_ : str

        to : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Moved
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.move_note(
                workspace="workspace",
                if_match="If-Match",
                from_="from",
                to="to",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.move_note(
            workspace, if_match=if_match, from_=from_, to=to, request_options=request_options
        )
        return _response.data

    async def search_notes(
        self,
        workspace: str,
        *,
        q: str,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Search:
        """
        Requires search. Literal saved-content search within scope; does not search drafts.

        Parameters
        ----------
        workspace : str

        q : str

        limit : typing.Optional[int]

        cursor : typing.Optional[int]
            Offset in current authorized results. Follow next_cursor; concurrent edits can shift pages.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Search
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search_notes(
                workspace="workspace",
                q="q",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_notes(
            workspace, q=q, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def sync_revisions(
        self,
        workspace: str,
        *,
        cursor: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPage:
        """
        Read-only incremental metadata inventory, requiring Read. First use creates a private empty inbox UUID. Cursor counts append-log entries, including filtered entries; retain next_cursor even on an empty page. limit bounds scanned entries. Fetch bytes separately. Histories containing any out-of-scope or hidden path are omitted in full. No snapshot isolation, no application acknowledgment and no source files changed. Restart cursor at zero when repairing from an older server backup.

        Parameters
        ----------
        workspace : str

        cursor : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPage
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync_revisions(
                workspace="workspace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_revisions(
            workspace, cursor=cursor, limit=limit, request_options=request_options
        )
        return _response.data

    async def publish_sync_revision(
        self,
        workspace_: str,
        *,
        workspace: str,
        revision: SyncRevision,
        expected: typing.Optional[str] = OMIT,
        content_base64: typing.Optional[str] = OMIT,
        branches: typing.Optional[typing.Sequence[SyncBranch]] = OMIT,
        history: typing.Optional[typing.Sequence[SyncRevision]] = OMIT,
        attachments: typing.Optional[typing.Sequence[SyncAttachment]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PublishSyncRevisionResponse:
        """
        Store one revision and its exact bytes atomically. Requires Read plus Create for genesis/resurrection, Update for a live successor, Move for a changed path, Delete for a tombstone. Review writes remain under proposals, including parent paths. Parents must already exist or be retained in the optional bounded branches envelope. Imported history requires authorization for each edge and is accepted only with its explicit two-parent resolution; only the resolution advances the head. Head conflicts return 409; the device retains its conflicting revision locally. Exact retries of accepted publication UUIDs succeed without rewinding heads, including a pre-prune retry after the operator has compacted acknowledged branch payloads. Response acknowledges inbox storage only, never source application. Limits per workspace: 10,000 revisions, 32 MiB cumulative decoded content and 64 MiB serialized state. Pruning is an offline operator action, never an HTTP permission.

        Parameters
        ----------
        workspace_ : str

        workspace : str
            Inbox UUID returned by the metadata page.

        revision : SyncRevision

        expected : typing.Optional[str]
            Observed current head, or null for a new note. Mismatch is 409.

        content_base64 : typing.Optional[str]
            Canonical standard base64 of up to 8 MiB. Null exactly when revision.content is null.

        branches : typing.Optional[typing.Sequence[SyncBranch]]
            Optional divergent history in parent-before-child order. Only accepted atomically with a two-parent resolution consuming the observed expected head. Total decoded bytes including result are limited to 8 MiB. Omitted for linear publications.

        history : typing.Optional[typing.Sequence[SyncRevision]]
            Metadata retained when an offline operator prune removes acknowledged divergent branch payloads. Clients preserve it to validate ancestry. Publishers cannot introduce this field. The combined branches and history count is limited to 20.

        attachments : typing.Optional[typing.Sequence[SyncAttachment]]
            Optional referenced local binary files. Paths are workspace-relative, scoped and unique. Combined note, attachment and branch bytes must fit 8 MiB. Tombstones cannot contain attachments. Publishing requires create and update permission.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublishSyncRevisionResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SyncRevision

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.publish_sync_revision(
                workspace_="workspace",
                workspace="workspace",
                revision=SyncRevision(
                    id="id",
                    note="note",
                    parents=["parents"],
                    device="device",
                    path="path",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_sync_revision(
            workspace_,
            workspace=workspace,
            revision=revision,
            expected=expected,
            content_base64=content_base64,
            branches=branches,
            history=history,
            attachments=attachments,
            request_options=request_options,
        )
        return _response.data

    async def sync_capacity(
        self, workspace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncCapacity:
        """
        How full this workspace's sync inbox is against the server's limits, requiring Read. Decoded content bytes and revisions, each with its ceiling. Nothing is purged automatically; a client should warn from 80% and not wait for the 507 that refuses a publication at 100%. Servers before 1.8.42 answer 404.

        Parameters
        ----------
        workspace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncCapacity
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync_capacity(
                workspace="workspace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_capacity(workspace, request_options=request_options)
        return _response.data

    async def fetch_sync_revision(
        self, workspace: str, revision: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncPublication:
        """
        Fetch original bytes for an authorized immutable revision. Requires Read and visibility of the note entire history. UUID knowledge never grants access.

        Parameters
        ----------
        workspace : str

        revision : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPublication
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.fetch_sync_revision(
                workspace="workspace",
                revision="revision",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.fetch_sync_revision(workspace, revision, request_options=request_options)
        return _response.data

    async def acknowledge_sync_application(
        self,
        workspace_: str,
        *,
        workspace: str,
        device: str,
        revision: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApplicationAcknowledgment:
        """
        Report one durable historical device application receipt. Requires Read and visibility of the entire note history. Workspace UUID must match; device UUID must be non-nil and is bound to the first authenticated credential that acknowledges it. A different credential cannot reuse that device. Exact retries are idempotent; backward acknowledgments are refused. At most 1024 devices. No source writes, retention or pruning is authorized. Response echoes the validated request only after atomic persistence.

        Parameters
        ----------
        workspace_ : str

        workspace : str

        device : str

        revision : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApplicationAcknowledgment
            Historical device receipt persisted; echoed request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.acknowledge_sync_application(
                workspace_="workspace",
                workspace="workspace",
                device="device",
                revision="revision",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.acknowledge_sync_application(
            workspace_, workspace=workspace, device=device, revision=revision, request_options=request_options
        )
        return _response.data

    async def sync_devices(
        self, workspace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncDevicesResponse:
        """
        The sync devices of this workspace, requiring Devices (ADR-096): each device, the label of the credential that owns it, the application receipts it holds, whether that credential is revoked, and whether it is the caller's own. Servers before 1.8.66 answer 404.

        Parameters
        ----------
        workspace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncDevicesResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync_devices(
                workspace="workspace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_devices(workspace, request_options=request_options)
        return _response.data

    async def sync_device_revoke(
        self, workspace: str, device: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncDevice:
        """
        Revoke the credential that owns another sync device of this workspace, requiring Devices (ADR-096). The caller's own device is refused with 409; revoking an already revoked credential answers the same row. Nothing is deleted: the device's receipts stay until the operator retires it on the host. Audited as sync_device_revoke with the device as target.

        Parameters
        ----------
        workspace : str

        device : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncDevice
            The device, now revoked

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.sync_device_revoke(
                workspace="workspace",
                device="device",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_device_revoke(workspace, device, request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
