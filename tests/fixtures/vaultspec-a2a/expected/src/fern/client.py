

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.active_runs_endpoint_v1runs_get_request_state import ActiveRunsEndpointV1RunsGetRequestState
from .types.active_runs_endpoint_v1runs_get_response import ActiveRunsEndpointV1RunsGetResponse
from .types.actor_token_bundle import ActorTokenBundle
from .types.presets_list_response import PresetsListResponse
from .types.provider_catalog_response import ProviderCatalogResponse
from .types.provider_catalog_selection import ProviderCatalogSelection
from .types.run_archive_response import RunArchiveResponse
from .types.run_cancel_response import RunCancelResponse
from .types.run_clarification_respond_response import RunClarificationRespondResponse
from .types.run_delete_response import RunDeleteResponse
from .types.run_history_response import RunHistoryResponse
from .types.run_message_response import RunMessageResponse
from .types.run_permission_respond_response import RunPermissionRespondResponse
from .types.run_stage import RunStage
from .types.run_start_endpoint_v1runs_post_response import RunStartEndpointV1RunsPostResponse
from .types.run_status_response import RunStatusResponse
from .types.service_state_response import ServiceStateResponse
from .types.team_status_v1response import TeamStatusV1Response
from .types.thread_metadata import ThreadMetadata
from .types.thread_status import ThreadStatus

if typing.TYPE_CHECKING:
    from .internal.client import AsyncInternalClient, InternalClient

OMIT = typing.cast(typing.Any, ...)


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
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._internal: typing.Optional[InternalClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def shutdown_endpoint_admin_shutdown_post(
        self,
        *,
        vaultspec_lifecycle_capability: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Initiate graceful server shutdown.

        Administrative shutdown is a receipt-bound lifecycle operation: it requires
        both authenticated runtime control (the attach credential) and receipt
        ownership (the lifecycle capability that discovery never references), so a
        foreign attachment that can reach the product surface still cannot stop the
        gateway.

        Run admission is closed first, so the gateway admits no new run while it
        drains; the in-process stop is then deferred briefly so this 202 flushes
        before the owning Uvicorn server begins its deadline-bound connection drain
        and application lifespan teardown.

        Parameters
        ----------
        vaultspec_lifecycle_capability : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.shutdown_endpoint_admin_shutdown_post()
        """
        _response = self._raw_client.shutdown_endpoint_admin_shutdown_post(
            vaultspec_lifecycle_capability=vaultspec_lifecycle_capability, request_options=request_options
        )
        return _response.data

    def active_runs_endpoint_v1runs_get(
        self,
        *,
        state: typing.Optional[ActiveRunsEndpointV1RunsGetRequestState] = None,
        workspace_root: typing.Optional[str] = None,
        feature_tag: typing.Optional[str] = None,
        status: typing.Optional[ThreadStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActiveRunsEndpointV1RunsGetResponse:
        """
        List runs: non-terminal by default, or every run including terminal ones.

        The default is unchanged and remains the capped identity projection of
        durable non-terminal runs that the engine contract certified - a caller that
        passes nothing sees exactly what it saw before, byte for byte.

        ``state=all`` is the history read, and it differs from discovery in more than
        which rows it returns. It answers through the paginated list service rather
        than the discovery one, because discovery exists to find live work and is
        capped for that purpose while history has to walk a store that only grows;
        that is why this mode carries a total and an offset. And it answers with a
        WIDER record, because the two readings are asked different questions: a
        viewer binding to live work needs an identity, while a reader of history is
        asking what happened and needs the projection that separates a healthy run
        from a degraded one.

        The two shapes are returned as two models rather than one union, so widening
        history cannot perturb a single byte of the certified discovery response.

        Parameters
        ----------
        state : typing.Optional[ActiveRunsEndpointV1RunsGetRequestState]

        workspace_root : typing.Optional[str]

        feature_tag : typing.Optional[str]

        status : typing.Optional[ThreadStatus]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActiveRunsEndpointV1RunsGetResponse
            The discovery reading for ``state=active`` and the wider history reading for ``state=all``.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.active_runs_endpoint_v1runs_get()
        """
        _response = self._raw_client.active_runs_endpoint_v1runs_get(
            state=state,
            workspace_root=workspace_root,
            feature_tag=feature_tag,
            status=status,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def run_start_endpoint_v1runs_post(
        self,
        *,
        team_preset: str,
        run_id: str,
        selection: ProviderCatalogSelection,
        stage: typing.Optional[RunStage] = OMIT,
        reservation_id: typing.Optional[str] = OMIT,
        message: typing.Optional[str] = OMIT,
        actor_tokens: typing.Optional[ActorTokenBundle] = OMIT,
        metadata: typing.Optional[ThreadMetadata] = OMIT,
        autonomous: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        feature_tag: typing.Optional[str] = OMIT,
        overrides: typing.Optional[typing.Dict[str, ProviderCatalogSelection]] = OMIT,
        fallbacks: typing.Optional[typing.Sequence[ProviderCatalogSelection]] = OMIT,
        feedback_batch_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunStartEndpointV1RunsPostResponse:
        """
        Start, prepare, commit, or release through the single run-start verb.

        The ``stage`` selector splits one verb into four shapes without growing the
        verb set: ``prepare`` reserves bounded capacity without tokens or a durable
        run; ``commit`` binds the exact actor-token role set to that reservation;
        ``release`` frees only an uncommitted reservation; and ``start`` (the
        default) preserves the one-shot engine/Compose path.

        Parameters
        ----------
        team_preset : str

        run_id : str

        selection : ProviderCatalogSelection

        stage : typing.Optional[RunStage]

        reservation_id : typing.Optional[str]

        message : typing.Optional[str]

        actor_tokens : typing.Optional[ActorTokenBundle]

        metadata : typing.Optional[ThreadMetadata]

        autonomous : typing.Optional[bool]

        title : typing.Optional[str]

        feature_tag : typing.Optional[str]

        overrides : typing.Optional[typing.Dict[str, ProviderCatalogSelection]]

        fallbacks : typing.Optional[typing.Sequence[ProviderCatalogSelection]]

        feedback_batch_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunStartEndpointV1RunsPostResponse
            Successful Response

        Examples
        --------
        from fern import FernApi, ProviderCatalogSelection

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_start_endpoint_v1runs_post(
            team_preset="team_preset",
            run_id="run_id",
            selection=ProviderCatalogSelection(
                schema_version=1,
                provider_id="provider_id",
                execution_mode="execution_mode",
                catalog_revision="catalog_revision",
                entry_id="entry_id",
            ),
        )
        """
        _response = self._raw_client.run_start_endpoint_v1runs_post(
            team_preset=team_preset,
            run_id=run_id,
            selection=selection,
            stage=stage,
            reservation_id=reservation_id,
            message=message,
            actor_tokens=actor_tokens,
            metadata=metadata,
            autonomous=autonomous,
            title=title,
            feature_tag=feature_tag,
            overrides=overrides,
            fallbacks=fallbacks,
            feedback_batch_id=feedback_batch_id,
            request_options=request_options,
        )
        return _response.data

    def run_status_endpoint_v1runs_run_id_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunStatusResponse:
        """
        Return the authoritative recovery snapshot for a run.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_status_endpoint_v1runs_run_id_get(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_status_endpoint_v1runs_run_id_get(run_id, request_options=request_options)
        return _response.data

    def run_delete_endpoint_v1runs_run_id_delete(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[RunDeleteResponse]:
        """
        Delete a run through the durable cross-store deletion saga.

        A replayed request resumes the same saga rather than starting a second
        teardown, so repeated calls converge on one deletion.

        Five outcomes, because the service distinguishes more states than two codes
        can carry: a lifecycle refusal before the saga begins, a clean deletion, a
        deletion that finalized over unremovable state, resumable incomplete
        cleanup, and an already-absent run. The retryable code is reserved for the
        genuinely resumable case - the abandoned case is terminal, and inviting a
        retry there would send the caller to a not-found.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[RunDeleteResponse]
            Deleted, but cleanup was abandoned over permanently unremovable state; the body names the kinds left behind.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_delete_endpoint_v1runs_run_id_delete(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_delete_endpoint_v1runs_run_id_delete(run_id, request_options=request_options)
        return _response.data

    def run_stream_endpoint_v1runs_run_id_stream_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Re-serve the run's bounded, versioned v1 SSE progress frames.

        The public streaming companion to run-status: run-status is the authoritative
        recovery snapshot, this is the droppable live progress relay. A run id is the
        thread id, so this delegates to the same stream builder the internal
        progress stream has always used - one code path, the same versioned
        256 KiB-bounded frames, the same terminal-replay-then-close semantics. Frames
        are non-authoritative by contract: a consumer reconciles run state from
        run-status, never from a relay frame.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_stream_endpoint_v1runs_run_id_stream_get(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_stream_endpoint_v1runs_run_id_stream_get(
            run_id, request_options=request_options
        )
        return _response.data

    def run_cancel_endpoint_v1runs_run_id_cancel_post(
        self,
        run_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunCancelResponse:
        """
        Cancel a run idempotently.

        Parameters
        ----------
        run_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunCancelResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_cancel_endpoint_v1runs_run_id_cancel_post(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_cancel_endpoint_v1runs_run_id_cancel_post(
            run_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    def run_history_endpoint_v1runs_run_id_history_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunHistoryResponse:
        """
        Read one run whole, including a terminal or archived one.

        Distinct from run-status by design. Run-status is the BOUNDED recovery
        snapshot an engine reconciles authority from, and widening it would have
        made every reconciliation pay for a transcript it does not read. This is the
        wide read for a consumer that wants the record: transcript, agents, plan,
        pending answers, and the run's metadata.

        "Whole" is a promise about honesty, not about always having everything. The
        transcript lives only in the checkpoint, and a checkpoint can be gone or
        unreachable; when it is, this answers 200 with the durable half of the
        record it CAN read - status, agents, plan, permissions, metadata - and says
        plainly that the transcript is not part of it. Refusing the whole read over
        an absent transcript would cost the caller the half that survived, and
        answering an unqualified empty message list would be worse still: silent
        loss dressed as a run that never spoke.

        The state snapshot is embedded rather than restated, so this response cannot
        drift from the snapshot it reports.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunHistoryResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_history_endpoint_v1runs_run_id_history_get(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_history_endpoint_v1runs_run_id_history_get(
            run_id, request_options=request_options
        )
        return _response.data

    def run_archive_endpoint_v1runs_run_id_archive_post(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunArchiveResponse:
        """
        Move a terminal run to the archived state.

        Archiving is not deletion: the run and its records survive, marked
        historical. A run whose state does not permit archiving is refused rather
        than silently ignored, and repeating the call on an already-archived run is
        that same refusal - the conflict IS the replay signal here.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunArchiveResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_archive_endpoint_v1runs_run_id_archive_post(
            run_id="run_id",
        )
        """
        _response = self._raw_client.run_archive_endpoint_v1runs_run_id_archive_post(
            run_id, request_options=request_options
        )
        return _response.data

    def team_status_endpoint_v1team_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TeamStatusV1Response:
        """
        Report the team's live operational projection.

        A read, and deliberately a narrow one: which agents exist and what state
        they are in, which runs are active, and what is awaiting an answer. It
        carries no prompt, no document body, and no credential - the same
        disclosure discipline the progress channel holds.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamStatusV1Response
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.team_status_endpoint_v1team_status_get()
        """
        _response = self._raw_client.team_status_endpoint_v1team_status_get(request_options=request_options)
        return _response.data

    def run_message_endpoint_v1runs_run_id_messages_post(
        self,
        run_id: str,
        *,
        content: str,
        idempotency_key: typing.Optional[str] = None,
        agent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunMessageResponse:
        """
        Send a follow-up turn into an existing run.

        Run-start cannot carry this. A repeat run identifier there is a REPLAY - it
        answers with the original run and never adopts the new body - so without
        this verb the versioned surface can start a run and watch it, but never say
        anything further to it.

        Accepted is not applied: the turn is handed to the worker and execution
        continues asynchronously, so a caller reconciles from the stream or
        run-status rather than from this response.

        Parameters
        ----------
        run_id : str

        content : str

        idempotency_key : typing.Optional[str]

        agent_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunMessageResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_message_endpoint_v1runs_run_id_messages_post(
            run_id="run_id",
            content="content",
        )
        """
        _response = self._raw_client.run_message_endpoint_v1runs_run_id_messages_post(
            run_id, content=content, idempotency_key=idempotency_key, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    def run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        option_id: str,
        idempotency_key: typing.Optional[str] = None,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunPermissionRespondResponse:
        """
        Answer a permission request the run raised on its progress stream.

        The versioned surface already POSES this question - ``permission_request``
        is an enumerated frame on run-stream - and this is where the answer returns.
        Without it the only answering channel is the transition surface, so retiring
        that surface would strand every paused run.

        The verb adds no state machine of its own: it is a versioned projection of
        the same answer path, so at-most-once behaviour comes from there. Answering
        twice replays the stored outcome rather than acting again, an answer arriving
        after the request was applied reports the duplicate without re-dispatching,
        and a superseded or expired request is refused with a journaled rejection
        that replays identically.

        Scoping matters as much as the answer. The request is resolved and checked
        against the run in the path BEFORE anything acts on it, so a guessed request
        id cannot be used to answer another run's question - and because that check
        precedes the service call, a mismatch has no effect at all rather than being
        detected after the fact.

        Parameters
        ----------
        run_id : str

        request_id : str

        option_id : str

        idempotency_key : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunPermissionRespondResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
            run_id="run_id",
            request_id="request_id",
            option_id="option_id",
        )
        """
        _response = self._raw_client.run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
            run_id,
            request_id,
            option_id=option_id,
            idempotency_key=idempotency_key,
            notes=notes,
            request_options=request_options,
        )
        return _response.data

    def run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        decline: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunClarificationRespondResponse:
        """
        Resolve through the durable clarification lease service.

        Parameters
        ----------
        run_id : str

        request_id : str

        answers : typing.Optional[typing.Dict[str, typing.Any]]

        prompt : typing.Optional[str]

        decline : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunClarificationRespondResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
            run_id="run_id",
            request_id="request_id",
        )
        """
        _response = (
            self._raw_client.run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
                run_id, request_id, answers=answers, prompt=prompt, decline=decline, request_options=request_options
            )
        )
        return _response.data

    def provider_catalog_endpoint_v1provider_catalog_get(
        self, *, workspace_root: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderCatalogResponse:
        """
        Serve prompt-free, execution-lane-specific catalogs for one workspace.

        Parameters
        ----------
        workspace_root : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderCatalogResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.provider_catalog_endpoint_v1provider_catalog_get(
            workspace_root="workspace_root",
        )
        """
        _response = self._raw_client.provider_catalog_endpoint_v1provider_catalog_get(
            workspace_root=workspace_root, request_options=request_options
        )
        return _response.data

    def presets_list_endpoint_v1presets_get(
        self, *, workspace_root: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PresetsListResponse:
        """
        List team presets truthfully, marking each loadable or unloadable.

        Resolution uses the requested workspace context so workspace-local presets
        are listed alongside the bundled set. A single preset that fails to load or
        validate is reported with ``loadable=False`` and a reason rather than
        omitted or allowed to crash the whole listing. File I/O runs off the event
        loop.

        Parameters
        ----------
        workspace_root : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetsListResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.presets_list_endpoint_v1presets_get()
        """
        _response = self._raw_client.presets_list_endpoint_v1presets_get(
            workspace_root=workspace_root, request_options=request_options
        )
        return _response.data

    def service_state_endpoint_v1service_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceStateResponse:
        """
        Return truthful, probe-backed readiness for the resident gateway.

        Runs the real dependency probes (database, checkpoint, worker) rather than
        reporting a hardcoded status, and separates process-alive from
        can-accept-run. Engine authoring-backend reachability is reported from
        non-blocking discovery-file freshness.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceStateResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.service_state_endpoint_v1service_get()
        """
        _response = self._raw_client.service_state_endpoint_v1service_get(request_options=request_options)
        return _response.data

    def health_endpoint_health_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Top-level health check: the one probe surface for external callers.

        Under the armed desktop profile the unauthenticated boundary discloses
        only the minimal liveness fact - no process identity, product identity, or
        product state - while an attach-authenticated caller additionally receives
        the readiness projection from the single readiness authority, computed
        over a live database probe. Only the authenticated branch probes: the
        unauthenticated answer stays a constant so it cannot be used to measure
        the gateway's dependencies.

        Both profiles PROBE rather than read off app state - the DB here and, on
        Compose and development, the checkpointer and worker as well - because a
        healthcheck that only reports what the process believes about itself
        cannot notice a dependency that has gone away.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.health_endpoint_health_get()
        """
        _response = self._raw_client.health_endpoint_health_get(request_options=request_options)
        return _response.data

    @property
    def internal(self):
        if self._internal is None:
            from .internal.client import InternalClient

            self._internal = InternalClient(client_wrapper=self._client_wrapper)
        return self._internal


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
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._internal: typing.Optional[AsyncInternalClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def shutdown_endpoint_admin_shutdown_post(
        self,
        *,
        vaultspec_lifecycle_capability: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, str]:
        """
        Initiate graceful server shutdown.

        Administrative shutdown is a receipt-bound lifecycle operation: it requires
        both authenticated runtime control (the attach credential) and receipt
        ownership (the lifecycle capability that discovery never references), so a
        foreign attachment that can reach the product surface still cannot stop the
        gateway.

        Run admission is closed first, so the gateway admits no new run while it
        drains; the in-process stop is then deferred briefly so this 202 flushes
        before the owning Uvicorn server begins its deadline-bound connection drain
        and application lifespan teardown.

        Parameters
        ----------
        vaultspec_lifecycle_capability : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.shutdown_endpoint_admin_shutdown_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.shutdown_endpoint_admin_shutdown_post(
            vaultspec_lifecycle_capability=vaultspec_lifecycle_capability, request_options=request_options
        )
        return _response.data

    async def active_runs_endpoint_v1runs_get(
        self,
        *,
        state: typing.Optional[ActiveRunsEndpointV1RunsGetRequestState] = None,
        workspace_root: typing.Optional[str] = None,
        feature_tag: typing.Optional[str] = None,
        status: typing.Optional[ThreadStatus] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ActiveRunsEndpointV1RunsGetResponse:
        """
        List runs: non-terminal by default, or every run including terminal ones.

        The default is unchanged and remains the capped identity projection of
        durable non-terminal runs that the engine contract certified - a caller that
        passes nothing sees exactly what it saw before, byte for byte.

        ``state=all`` is the history read, and it differs from discovery in more than
        which rows it returns. It answers through the paginated list service rather
        than the discovery one, because discovery exists to find live work and is
        capped for that purpose while history has to walk a store that only grows;
        that is why this mode carries a total and an offset. And it answers with a
        WIDER record, because the two readings are asked different questions: a
        viewer binding to live work needs an identity, while a reader of history is
        asking what happened and needs the projection that separates a healthy run
        from a degraded one.

        The two shapes are returned as two models rather than one union, so widening
        history cannot perturb a single byte of the certified discovery response.

        Parameters
        ----------
        state : typing.Optional[ActiveRunsEndpointV1RunsGetRequestState]

        workspace_root : typing.Optional[str]

        feature_tag : typing.Optional[str]

        status : typing.Optional[ThreadStatus]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActiveRunsEndpointV1RunsGetResponse
            The discovery reading for ``state=active`` and the wider history reading for ``state=all``.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.active_runs_endpoint_v1runs_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.active_runs_endpoint_v1runs_get(
            state=state,
            workspace_root=workspace_root,
            feature_tag=feature_tag,
            status=status,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def run_start_endpoint_v1runs_post(
        self,
        *,
        team_preset: str,
        run_id: str,
        selection: ProviderCatalogSelection,
        stage: typing.Optional[RunStage] = OMIT,
        reservation_id: typing.Optional[str] = OMIT,
        message: typing.Optional[str] = OMIT,
        actor_tokens: typing.Optional[ActorTokenBundle] = OMIT,
        metadata: typing.Optional[ThreadMetadata] = OMIT,
        autonomous: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        feature_tag: typing.Optional[str] = OMIT,
        overrides: typing.Optional[typing.Dict[str, ProviderCatalogSelection]] = OMIT,
        fallbacks: typing.Optional[typing.Sequence[ProviderCatalogSelection]] = OMIT,
        feedback_batch_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunStartEndpointV1RunsPostResponse:
        """
        Start, prepare, commit, or release through the single run-start verb.

        The ``stage`` selector splits one verb into four shapes without growing the
        verb set: ``prepare`` reserves bounded capacity without tokens or a durable
        run; ``commit`` binds the exact actor-token role set to that reservation;
        ``release`` frees only an uncommitted reservation; and ``start`` (the
        default) preserves the one-shot engine/Compose path.

        Parameters
        ----------
        team_preset : str

        run_id : str

        selection : ProviderCatalogSelection

        stage : typing.Optional[RunStage]

        reservation_id : typing.Optional[str]

        message : typing.Optional[str]

        actor_tokens : typing.Optional[ActorTokenBundle]

        metadata : typing.Optional[ThreadMetadata]

        autonomous : typing.Optional[bool]

        title : typing.Optional[str]

        feature_tag : typing.Optional[str]

        overrides : typing.Optional[typing.Dict[str, ProviderCatalogSelection]]

        fallbacks : typing.Optional[typing.Sequence[ProviderCatalogSelection]]

        feedback_batch_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunStartEndpointV1RunsPostResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ProviderCatalogSelection

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_start_endpoint_v1runs_post(
                team_preset="team_preset",
                run_id="run_id",
                selection=ProviderCatalogSelection(
                    schema_version=1,
                    provider_id="provider_id",
                    execution_mode="execution_mode",
                    catalog_revision="catalog_revision",
                    entry_id="entry_id",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_start_endpoint_v1runs_post(
            team_preset=team_preset,
            run_id=run_id,
            selection=selection,
            stage=stage,
            reservation_id=reservation_id,
            message=message,
            actor_tokens=actor_tokens,
            metadata=metadata,
            autonomous=autonomous,
            title=title,
            feature_tag=feature_tag,
            overrides=overrides,
            fallbacks=fallbacks,
            feedback_batch_id=feedback_batch_id,
            request_options=request_options,
        )
        return _response.data

    async def run_status_endpoint_v1runs_run_id_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunStatusResponse:
        """
        Return the authoritative recovery snapshot for a run.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_status_endpoint_v1runs_run_id_get(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_status_endpoint_v1runs_run_id_get(
            run_id, request_options=request_options
        )
        return _response.data

    async def run_delete_endpoint_v1runs_run_id_delete(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[RunDeleteResponse]:
        """
        Delete a run through the durable cross-store deletion saga.

        A replayed request resumes the same saga rather than starting a second
        teardown, so repeated calls converge on one deletion.

        Five outcomes, because the service distinguishes more states than two codes
        can carry: a lifecycle refusal before the saga begins, a clean deletion, a
        deletion that finalized over unremovable state, resumable incomplete
        cleanup, and an already-absent run. The retryable code is reserved for the
        genuinely resumable case - the abandoned case is terminal, and inviting a
        retry there would send the caller to a not-found.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[RunDeleteResponse]
            Deleted, but cleanup was abandoned over permanently unremovable state; the body names the kinds left behind.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_delete_endpoint_v1runs_run_id_delete(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_delete_endpoint_v1runs_run_id_delete(
            run_id, request_options=request_options
        )
        return _response.data

    async def run_stream_endpoint_v1runs_run_id_stream_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Re-serve the run's bounded, versioned v1 SSE progress frames.

        The public streaming companion to run-status: run-status is the authoritative
        recovery snapshot, this is the droppable live progress relay. A run id is the
        thread id, so this delegates to the same stream builder the internal
        progress stream has always used - one code path, the same versioned
        256 KiB-bounded frames, the same terminal-replay-then-close semantics. Frames
        are non-authoritative by contract: a consumer reconciles run state from
        run-status, never from a relay frame.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_stream_endpoint_v1runs_run_id_stream_get(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_stream_endpoint_v1runs_run_id_stream_get(
            run_id, request_options=request_options
        )
        return _response.data

    async def run_cancel_endpoint_v1runs_run_id_cancel_post(
        self,
        run_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunCancelResponse:
        """
        Cancel a run idempotently.

        Parameters
        ----------
        run_id : str

        idempotency_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunCancelResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_cancel_endpoint_v1runs_run_id_cancel_post(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_cancel_endpoint_v1runs_run_id_cancel_post(
            run_id, idempotency_key=idempotency_key, request_options=request_options
        )
        return _response.data

    async def run_history_endpoint_v1runs_run_id_history_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunHistoryResponse:
        """
        Read one run whole, including a terminal or archived one.

        Distinct from run-status by design. Run-status is the BOUNDED recovery
        snapshot an engine reconciles authority from, and widening it would have
        made every reconciliation pay for a transcript it does not read. This is the
        wide read for a consumer that wants the record: transcript, agents, plan,
        pending answers, and the run's metadata.

        "Whole" is a promise about honesty, not about always having everything. The
        transcript lives only in the checkpoint, and a checkpoint can be gone or
        unreachable; when it is, this answers 200 with the durable half of the
        record it CAN read - status, agents, plan, permissions, metadata - and says
        plainly that the transcript is not part of it. Refusing the whole read over
        an absent transcript would cost the caller the half that survived, and
        answering an unqualified empty message list would be worse still: silent
        loss dressed as a run that never spoke.

        The state snapshot is embedded rather than restated, so this response cannot
        drift from the snapshot it reports.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunHistoryResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_history_endpoint_v1runs_run_id_history_get(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_history_endpoint_v1runs_run_id_history_get(
            run_id, request_options=request_options
        )
        return _response.data

    async def run_archive_endpoint_v1runs_run_id_archive_post(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RunArchiveResponse:
        """
        Move a terminal run to the archived state.

        Archiving is not deletion: the run and its records survive, marked
        historical. A run whose state does not permit archiving is refused rather
        than silently ignored, and repeating the call on an already-archived run is
        that same refusal - the conflict IS the replay signal here.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunArchiveResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_archive_endpoint_v1runs_run_id_archive_post(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_archive_endpoint_v1runs_run_id_archive_post(
            run_id, request_options=request_options
        )
        return _response.data

    async def team_status_endpoint_v1team_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TeamStatusV1Response:
        """
        Report the team's live operational projection.

        A read, and deliberately a narrow one: which agents exist and what state
        they are in, which runs are active, and what is awaiting an answer. It
        carries no prompt, no document body, and no credential - the same
        disclosure discipline the progress channel holds.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TeamStatusV1Response
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.team_status_endpoint_v1team_status_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.team_status_endpoint_v1team_status_get(request_options=request_options)
        return _response.data

    async def run_message_endpoint_v1runs_run_id_messages_post(
        self,
        run_id: str,
        *,
        content: str,
        idempotency_key: typing.Optional[str] = None,
        agent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunMessageResponse:
        """
        Send a follow-up turn into an existing run.

        Run-start cannot carry this. A repeat run identifier there is a REPLAY - it
        answers with the original run and never adopts the new body - so without
        this verb the versioned surface can start a run and watch it, but never say
        anything further to it.

        Accepted is not applied: the turn is handed to the worker and execution
        continues asynchronously, so a caller reconciles from the stream or
        run-status rather than from this response.

        Parameters
        ----------
        run_id : str

        content : str

        idempotency_key : typing.Optional[str]

        agent_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunMessageResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_message_endpoint_v1runs_run_id_messages_post(
                run_id="run_id",
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_message_endpoint_v1runs_run_id_messages_post(
            run_id, content=content, idempotency_key=idempotency_key, agent_id=agent_id, request_options=request_options
        )
        return _response.data

    async def run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        option_id: str,
        idempotency_key: typing.Optional[str] = None,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunPermissionRespondResponse:
        """
        Answer a permission request the run raised on its progress stream.

        The versioned surface already POSES this question - ``permission_request``
        is an enumerated frame on run-stream - and this is where the answer returns.
        Without it the only answering channel is the transition surface, so retiring
        that surface would strand every paused run.

        The verb adds no state machine of its own: it is a versioned projection of
        the same answer path, so at-most-once behaviour comes from there. Answering
        twice replays the stored outcome rather than acting again, an answer arriving
        after the request was applied reports the duplicate without re-dispatching,
        and a superseded or expired request is refused with a journaled rejection
        that replays identically.

        Scoping matters as much as the answer. The request is resolved and checked
        against the run in the path BEFORE anything acts on it, so a guessed request
        id cannot be used to answer another run's question - and because that check
        precedes the service call, a mismatch has no effect at all rather than being
        detected after the fact.

        Parameters
        ----------
        run_id : str

        request_id : str

        option_id : str

        idempotency_key : typing.Optional[str]

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunPermissionRespondResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
                run_id="run_id",
                request_id="request_id",
                option_id="option_id",
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
                run_id,
                request_id,
                option_id=option_id,
                idempotency_key=idempotency_key,
                notes=notes,
                request_options=request_options,
            )
        )
        return _response.data

    async def run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        decline: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RunClarificationRespondResponse:
        """
        Resolve through the durable clarification lease service.

        Parameters
        ----------
        run_id : str

        request_id : str

        answers : typing.Optional[typing.Dict[str, typing.Any]]

        prompt : typing.Optional[str]

        decline : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunClarificationRespondResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
                run_id="run_id",
                request_id="request_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
            run_id, request_id, answers=answers, prompt=prompt, decline=decline, request_options=request_options
        )
        return _response.data

    async def provider_catalog_endpoint_v1provider_catalog_get(
        self, *, workspace_root: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderCatalogResponse:
        """
        Serve prompt-free, execution-lane-specific catalogs for one workspace.

        Parameters
        ----------
        workspace_root : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderCatalogResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.provider_catalog_endpoint_v1provider_catalog_get(
                workspace_root="workspace_root",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.provider_catalog_endpoint_v1provider_catalog_get(
            workspace_root=workspace_root, request_options=request_options
        )
        return _response.data

    async def presets_list_endpoint_v1presets_get(
        self, *, workspace_root: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> PresetsListResponse:
        """
        List team presets truthfully, marking each loadable or unloadable.

        Resolution uses the requested workspace context so workspace-local presets
        are listed alongside the bundled set. A single preset that fails to load or
        validate is reported with ``loadable=False`` and a reason rather than
        omitted or allowed to crash the whole listing. File I/O runs off the event
        loop.

        Parameters
        ----------
        workspace_root : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresetsListResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.presets_list_endpoint_v1presets_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.presets_list_endpoint_v1presets_get(
            workspace_root=workspace_root, request_options=request_options
        )
        return _response.data

    async def service_state_endpoint_v1service_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServiceStateResponse:
        """
        Return truthful, probe-backed readiness for the resident gateway.

        Runs the real dependency probes (database, checkpoint, worker) rather than
        reporting a hardcoded status, and separates process-alive from
        can-accept-run. Engine authoring-backend reachability is reported from
        non-blocking discovery-file freshness.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServiceStateResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.service_state_endpoint_v1service_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.service_state_endpoint_v1service_get(request_options=request_options)
        return _response.data

    async def health_endpoint_health_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Top-level health check: the one probe surface for external callers.

        Under the armed desktop profile the unauthenticated boundary discloses
        only the minimal liveness fact - no process identity, product identity, or
        product state - while an attach-authenticated caller additionally receives
        the readiness projection from the single readiness authority, computed
        over a live database probe. Only the authenticated branch probes: the
        unauthenticated answer stays a constant so it cannot be used to measure
        the gateway's dependencies.

        Both profiles PROBE rather than read off app state - the DB here and, on
        Compose and development, the checkpointer and worker as well - because a
        healthcheck that only reports what the process believes about itself
        cannot notice a dependency that has gone away.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.health_endpoint_health_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.health_endpoint_health_get(request_options=request_options)
        return _response.data

    @property
    def internal(self):
        if self._internal is None:
            from .internal.client import AsyncInternalClient

            self._internal = AsyncInternalClient(client_wrapper=self._client_wrapper)
        return self._internal
