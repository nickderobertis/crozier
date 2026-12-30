

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .errors.conflict_error import ConflictError
from .errors.forbidden_error import ForbiddenError
from .errors.not_found_error import NotFoundError
from .errors.service_unavailable_error import ServiceUnavailableError
from .errors.unauthorized_error import UnauthorizedError
from .errors.unprocessable_entity_error import UnprocessableEntityError
from .types.active_runs_endpoint_v1runs_get_request_state import ActiveRunsEndpointV1RunsGetRequestState
from .types.active_runs_endpoint_v1runs_get_response import ActiveRunsEndpointV1RunsGetResponse
from .types.actor_token_bundle import ActorTokenBundle
from .types.http_validation_error import HttpValidationError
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def shutdown_endpoint_admin_shutdown_post(
        self,
        *,
        vaultspec_lifecycle_capability: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, str]]:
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
        HttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/shutdown",
            method="POST",
            headers={
                "X-Vaultspec-Lifecycle-Capability": str(vaultspec_lifecycle_capability)
                if vaultspec_lifecycle_capability is not None
                else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ActiveRunsEndpointV1RunsGetResponse]:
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
        HttpResponse[ActiveRunsEndpointV1RunsGetResponse]
            The discovery reading for ``state=active`` and the wider history reading for ``state=all``.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/runs",
            method="GET",
            params={
                "state": state,
                "workspace_root": workspace_root,
                "feature_tag": feature_tag,
                "status": status,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActiveRunsEndpointV1RunsGetResponse,
                    parse_obj_as(
                        type_=ActiveRunsEndpointV1RunsGetResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[RunStartEndpointV1RunsPostResponse]:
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
        HttpResponse[RunStartEndpointV1RunsPostResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/runs",
            method="POST",
            json={
                "stage": stage,
                "reservation_id": reservation_id,
                "team_preset": team_preset,
                "message": message,
                "actor_tokens": convert_and_respect_annotation_metadata(
                    object_=actor_tokens, annotation=typing.Optional[ActorTokenBundle], direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Optional[ThreadMetadata], direction="write"
                ),
                "autonomous": autonomous,
                "title": title,
                "feature_tag": feature_tag,
                "run_id": run_id,
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=ProviderCatalogSelection, direction="write"
                ),
                "overrides": convert_and_respect_annotation_metadata(
                    object_=overrides, annotation=typing.Dict[str, ProviderCatalogSelection], direction="write"
                ),
                "fallbacks": convert_and_respect_annotation_metadata(
                    object_=fallbacks, annotation=typing.Sequence[ProviderCatalogSelection], direction="write"
                ),
                "feedback_batch_id": feedback_batch_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunStartEndpointV1RunsPostResponse,
                    parse_obj_as(
                        type_=RunStartEndpointV1RunsPostResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_status_endpoint_v1runs_run_id_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RunStatusResponse]:
        """
        Return the authoritative recovery snapshot for a run.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RunStatusResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunStatusResponse,
                    parse_obj_as(
                        type_=RunStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_delete_endpoint_v1runs_run_id_delete(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[RunDeleteResponse]]:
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
        HttpResponse[typing.Optional[RunDeleteResponse]]
            Deleted, but cleanup was abandoned over permanently unremovable state; the body names the kinds left behind.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[RunDeleteResponse],
                    parse_obj_as(
                        type_=typing.Optional[RunDeleteResponse],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_stream_endpoint_v1runs_run_id_stream_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/stream",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_cancel_endpoint_v1runs_run_id_cancel_post(
        self,
        run_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunCancelResponse]:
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
        HttpResponse[RunCancelResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
            headers={
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunCancelResponse,
                    parse_obj_as(
                        type_=RunCancelResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_history_endpoint_v1runs_run_id_history_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RunHistoryResponse]:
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
        HttpResponse[RunHistoryResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunHistoryResponse,
                    parse_obj_as(
                        type_=RunHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_archive_endpoint_v1runs_run_id_archive_post(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RunArchiveResponse]:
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
        HttpResponse[RunArchiveResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunArchiveResponse,
                    parse_obj_as(
                        type_=RunArchiveResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def team_status_endpoint_v1team_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TeamStatusV1Response]:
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
        HttpResponse[TeamStatusV1Response]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/team/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TeamStatusV1Response,
                    parse_obj_as(
                        type_=TeamStatusV1Response,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_message_endpoint_v1runs_run_id_messages_post(
        self,
        run_id: str,
        *,
        content: str,
        idempotency_key: typing.Optional[str] = None,
        agent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunMessageResponse]:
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
        HttpResponse[RunMessageResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/messages",
            method="POST",
            json={
                "content": content,
                "agent_id": agent_id,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunMessageResponse,
                    parse_obj_as(
                        type_=RunMessageResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        option_id: str,
        idempotency_key: typing.Optional[str] = None,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunPermissionRespondResponse]:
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
        HttpResponse[RunPermissionRespondResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/permissions/{encode_path_param(request_id)}/respond",
            method="POST",
            json={
                "option_id": option_id,
                "notes": notes,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunPermissionRespondResponse,
                    parse_obj_as(
                        type_=RunPermissionRespondResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        decline: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RunClarificationRespondResponse]:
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
        HttpResponse[RunClarificationRespondResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/clarifications/{encode_path_param(request_id)}/respond",
            method="POST",
            json={
                "answers": answers,
                "prompt": prompt,
                "decline": decline,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunClarificationRespondResponse,
                    parse_obj_as(
                        type_=RunClarificationRespondResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def provider_catalog_endpoint_v1provider_catalog_get(
        self, *, workspace_root: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ProviderCatalogResponse]:
        """
        Serve prompt-free, execution-lane-specific catalogs for one workspace.

        Parameters
        ----------
        workspace_root : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ProviderCatalogResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/provider-catalog",
            method="GET",
            params={
                "workspace_root": workspace_root,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderCatalogResponse,
                    parse_obj_as(
                        type_=ProviderCatalogResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def presets_list_endpoint_v1presets_get(
        self, *, workspace_root: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PresetsListResponse]:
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
        HttpResponse[PresetsListResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/presets",
            method="GET",
            params={
                "workspace_root": workspace_root,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresetsListResponse,
                    parse_obj_as(
                        type_=PresetsListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def service_state_endpoint_v1service_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServiceStateResponse]:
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
        HttpResponse[ServiceStateResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/service",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServiceStateResponse,
                    parse_obj_as(
                        type_=ServiceStateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def health_endpoint_health_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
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
        HttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def shutdown_endpoint_admin_shutdown_post(
        self,
        *,
        vaultspec_lifecycle_capability: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, str]]:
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
        AsyncHttpResponse[typing.Dict[str, str]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/shutdown",
            method="POST",
            headers={
                "X-Vaultspec-Lifecycle-Capability": str(vaultspec_lifecycle_capability)
                if vaultspec_lifecycle_capability is not None
                else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, str],
                    parse_obj_as(
                        type_=typing.Dict[str, str],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ActiveRunsEndpointV1RunsGetResponse]:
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
        AsyncHttpResponse[ActiveRunsEndpointV1RunsGetResponse]
            The discovery reading for ``state=active`` and the wider history reading for ``state=all``.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/runs",
            method="GET",
            params={
                "state": state,
                "workspace_root": workspace_root,
                "feature_tag": feature_tag,
                "status": status,
                "limit": limit,
                "offset": offset,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ActiveRunsEndpointV1RunsGetResponse,
                    parse_obj_as(
                        type_=ActiveRunsEndpointV1RunsGetResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[RunStartEndpointV1RunsPostResponse]:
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
        AsyncHttpResponse[RunStartEndpointV1RunsPostResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/runs",
            method="POST",
            json={
                "stage": stage,
                "reservation_id": reservation_id,
                "team_preset": team_preset,
                "message": message,
                "actor_tokens": convert_and_respect_annotation_metadata(
                    object_=actor_tokens, annotation=typing.Optional[ActorTokenBundle], direction="write"
                ),
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=typing.Optional[ThreadMetadata], direction="write"
                ),
                "autonomous": autonomous,
                "title": title,
                "feature_tag": feature_tag,
                "run_id": run_id,
                "selection": convert_and_respect_annotation_metadata(
                    object_=selection, annotation=ProviderCatalogSelection, direction="write"
                ),
                "overrides": convert_and_respect_annotation_metadata(
                    object_=overrides, annotation=typing.Dict[str, ProviderCatalogSelection], direction="write"
                ),
                "fallbacks": convert_and_respect_annotation_metadata(
                    object_=fallbacks, annotation=typing.Sequence[ProviderCatalogSelection], direction="write"
                ),
                "feedback_batch_id": feedback_batch_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunStartEndpointV1RunsPostResponse,
                    parse_obj_as(
                        type_=RunStartEndpointV1RunsPostResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_status_endpoint_v1runs_run_id_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RunStatusResponse]:
        """
        Return the authoritative recovery snapshot for a run.

        Parameters
        ----------
        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RunStatusResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunStatusResponse,
                    parse_obj_as(
                        type_=RunStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_delete_endpoint_v1runs_run_id_delete(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[RunDeleteResponse]]:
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
        AsyncHttpResponse[typing.Optional[RunDeleteResponse]]
            Deleted, but cleanup was abandoned over permanently unremovable state; the body names the kinds left behind.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[RunDeleteResponse],
                    parse_obj_as(
                        type_=typing.Optional[RunDeleteResponse],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_stream_endpoint_v1runs_run_id_stream_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/stream",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_cancel_endpoint_v1runs_run_id_cancel_post(
        self,
        run_id: str,
        *,
        idempotency_key: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunCancelResponse]:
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
        AsyncHttpResponse[RunCancelResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
            headers={
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunCancelResponse,
                    parse_obj_as(
                        type_=RunCancelResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_history_endpoint_v1runs_run_id_history_get(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RunHistoryResponse]:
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
        AsyncHttpResponse[RunHistoryResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunHistoryResponse,
                    parse_obj_as(
                        type_=RunHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_archive_endpoint_v1runs_run_id_archive_post(
        self, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RunArchiveResponse]:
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
        AsyncHttpResponse[RunArchiveResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/archive",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunArchiveResponse,
                    parse_obj_as(
                        type_=RunArchiveResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def team_status_endpoint_v1team_status_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TeamStatusV1Response]:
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
        AsyncHttpResponse[TeamStatusV1Response]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/team/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TeamStatusV1Response,
                    parse_obj_as(
                        type_=TeamStatusV1Response,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_message_endpoint_v1runs_run_id_messages_post(
        self,
        run_id: str,
        *,
        content: str,
        idempotency_key: typing.Optional[str] = None,
        agent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunMessageResponse]:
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
        AsyncHttpResponse[RunMessageResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/messages",
            method="POST",
            json={
                "content": content,
                "agent_id": agent_id,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunMessageResponse,
                    parse_obj_as(
                        type_=RunMessageResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        option_id: str,
        idempotency_key: typing.Optional[str] = None,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunPermissionRespondResponse]:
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
        AsyncHttpResponse[RunPermissionRespondResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/permissions/{encode_path_param(request_id)}/respond",
            method="POST",
            json={
                "option_id": option_id,
                "notes": notes,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunPermissionRespondResponse,
                    parse_obj_as(
                        type_=RunPermissionRespondResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
        self,
        run_id: str,
        request_id: str,
        *,
        answers: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        prompt: typing.Optional[str] = OMIT,
        decline: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RunClarificationRespondResponse]:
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
        AsyncHttpResponse[RunClarificationRespondResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/runs/{encode_path_param(run_id)}/clarifications/{encode_path_param(request_id)}/respond",
            method="POST",
            json={
                "answers": answers,
                "prompt": prompt,
                "decline": decline,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RunClarificationRespondResponse,
                    parse_obj_as(
                        type_=RunClarificationRespondResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def provider_catalog_endpoint_v1provider_catalog_get(
        self, *, workspace_root: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ProviderCatalogResponse]:
        """
        Serve prompt-free, execution-lane-specific catalogs for one workspace.

        Parameters
        ----------
        workspace_root : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ProviderCatalogResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/provider-catalog",
            method="GET",
            params={
                "workspace_root": workspace_root,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ProviderCatalogResponse,
                    parse_obj_as(
                        type_=ProviderCatalogResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def presets_list_endpoint_v1presets_get(
        self, *, workspace_root: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PresetsListResponse]:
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
        AsyncHttpResponse[PresetsListResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/presets",
            method="GET",
            params={
                "workspace_root": workspace_root,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PresetsListResponse,
                    parse_obj_as(
                        type_=PresetsListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def service_state_endpoint_v1service_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServiceStateResponse]:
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
        AsyncHttpResponse[ServiceStateResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/service",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServiceStateResponse,
                    parse_obj_as(
                        type_=ServiceStateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def health_endpoint_health_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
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
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
