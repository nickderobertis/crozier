

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.conflict_error import ConflictError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.accepted_thread import AcceptedThread
from ..types.created_cv import CreatedCv
from ..types.cv_summary import CvSummary
from ..types.http_validation_error import HttpValidationError
from ..types.job_spec import JobSpec
from ..types.ok_response import OkResponse
from ..types.render_bundle import RenderBundle
from ..types.review_bundle import ReviewBundle
from ..types.saved_review import SavedReview
from ..types.thread_decision import ThreadDecision
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCvClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_cvs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CvSummary]]:
        """
        Every tailored CV in the workspace, newest first, as lightweight summaries for the dashboard
        list. Scoped to the path workspace (invariant 8); a non-member fails closed in the auth dep,
        never here.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CvSummary]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CvSummary],
                    parse_obj_as(
                        type_=typing.List[CvSummary],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_cv(
        self, workspace_id: str, *, job_spec: JobSpec, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreatedCv]:
        """
        Tailor the workspace's STORED master to the job, run the provenance gate, then persist
        (owner-only). The master is loaded server-side (invariant 2): provenance is grounded in stored
        truth, never client-supplied JSON. 404 if the owner hasn't saved a master yet.

        Parameters
        ----------
        workspace_id : str

        job_spec : JobSpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreatedCv]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv",
            method="POST",
            json={
                "jobSpec": convert_and_respect_annotation_metadata(
                    object_=job_spec, annotation=JobSpec, direction="write"
                ),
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
                    CreatedCv,
                    parse_obj_as(
                        type_=CreatedCv,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_from_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreatedCv]:
        """
        Build an AI-free **verbatim draft** from the workspace's stored master and persist it
        (owner-only). No provider key needed: every bullet is a verbatim copy of a master highlight, so
        the draft has zero net-new bullets and export is never blocked — the keyless path that closes
        the loop without a key. 404 if no master is stored yet.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreatedCv]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/from-master",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreatedCv,
                    parse_obj_as(
                        type_=CreatedCv,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def read_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RenderBundle]:
        """
        The `{master, cv}` preview bundle. Not sign-off-gated — preview shows net-new bullets so
        the owner can decide; export (below) is what the sign-off gate blocks.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RenderBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OkResponse]:
        """
        Owner deletes a tailored CV and its dashboard label. Unknown or cross-tenant id → **404**
        (the store filters on `(workspace_id, cv_id)`, so no other tenant's CV is reachable). Returns
        `200 {ok}` (not 204) so the shared `api()` client, which parses every body, doesn't throw.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OkResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OkResponse,
                    parse_obj_as(
                        type_=OkResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def apply_corrections(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        threads: typing.Optional[typing.Sequence[AcceptedThread]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RenderBundle]:
        """
        Owner applies accepted review threads as Corrector rewrites (dec #7). A cheap preflight
        rejects a stale/locked CV **before** the billed LLM; the Claude call then runs OUTSIDE any DB
        transaction (a session-free authoring runner + a committed preflight), and the short critical
        section guards + saves under the lock. v1 corrects only **bullet**-anchored threads (item /
        section / summary are advisory-only); the server trusts the client threads as INPUT only — the
        output structural guard + selective re-ground decide what persists (invariant 2). 404 unknown
        id; 409 stale / locked; 422 a structurally-invalid or blank/oversized correction, or no
        correctable bullet thread; 503 if the Anthropic tier/key is unset (preflight).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        threads : typing.Optional[typing.Sequence[AcceptedThread]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RenderBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/apply",
            method="POST",
            json={
                "baseVersion": base_version,
                "threads": convert_and_respect_annotation_metadata(
                    object_=threads, annotation=typing.Sequence[AcceptedThread], direction="write"
                ),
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
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def edit_bullet(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_id: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RenderBundle]:
        """
        Owner edits one tailored bullet's text. The server re-grounds just that bullet (invariant 2):
        a grounded bullet stays grounded (verbatim→reworded), a net-new bullet stays gated. 422 for an
        unknown bullet id; 409 if the CV was changed concurrently (reload and retry).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_id : str

        text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RenderBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/edit",
            method="POST",
            json={
                "baseVersion": base_version,
                "bulletId": bullet_id,
                "text": text,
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
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def export_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[RenderBundle]:
        """
        Gate-checked render bundle (invariant 2). 409 with the blocking bullet ids while any net-new
        bullet is unsigned; otherwise the `{master, cv}` cleared for render. Owner-only.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RenderBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/export",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def read_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[SavedReview]]:
        """
        The persisted latest review run for a CV (owner-only), or **200-null** when none is stored
        (ADR 0013). Deliberately NOT 404: the rehydrate probe fires on every workspace mount, and a 404
        would reintroduce the console noise. A stored bundle that no longer validates against the
        current `ReviewBundle` (a schema skew — `CamelModel` is `extra="forbid"`) also reads as
        **200-null** with a warning, so a contract change self-heals as "no review" instead of a 500.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[SavedReview]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[SavedReview],
                    parse_obj_as(
                        type_=typing.Optional[SavedReview],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def review_cv(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReviewBundle]:
        """
        Run the AI review panel over a stored CV (owner-only) — Editor / Fact-Checker / Spotter and,
        when the CV targets a job, the Gatekeeper. The CV + its stored master + `JobSpec` load
        server-side (invariants 2 & 8); the adjudicators read the `TailoredCV` JSON (ADR 0010). A
        no-job draft runs only the job-independent agents (Fact-Checker + Spotter), so `gatekeeper` /
        `editor` stay null. With `Accept: text/event-stream` the panel STREAMS per-agent SSE
        (`AgentStarted` / `AgentReport` / `AgentDone`, terminal `RunDone`); otherwise it blocks and
        returns the full `ReviewBundle`. **Advisory** — nothing here gates export (invariant 2); only
        sign-off does. Provider config (unset tier / missing key) → 503 preflight; a per-agent in-flight
        failure DEGRADES (it lands in `failures` / an `AgentDone(ok=false)`), it never fails the request
        (invariant 5 is met by surfacing it explicitly, not by an HTTP error).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReviewBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review",
            method="POST",
            json={
                "baseVersion": base_version,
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
                    ReviewBundle,
                    parse_obj_as(
                        type_=ReviewBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def clear_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OkResponse]:
        """
        Owner clears the persisted review for a CV (the "Clear review" action): wipe the run + its
        per-finding decisions so the panel/diff reset. Idempotent — `delete_review` is 0-row-safe, so a
        second clear (or clearing a never-reviewed CV) is a **200 no-op**, never a 404. Needs a
        commit: `delete_review` rides the caller's transaction (like the GET's orphan-delete).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OkResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OkResponse,
                    parse_obj_as(
                        type_=OkResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_review_decisions(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        cv_version: int,
        decisions: typing.Dict[str, ThreadDecision],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OkResponse]:
        """
        Persist the owner's WHOLE per-finding decisions snapshot for a stored review (owner-only,
        ADR 0013) — whole-snapshot last-write-wins at the same review version (invariant 7). **404**
        (`ReviewNotFound`) if no review is stored; **409** (`ReviewVersionConflict`) if the stored
        review is a different CV version than the client shows (it was re-run since) — the server-side
        defense against a stale writer; **422** if the body is over bounds (≤512 entries, ≤512
        chars/key).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        cv_version : int

        decisions : typing.Dict[str, ThreadDecision]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OkResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review/decisions",
            method="PUT",
            json={
                "cvVersion": cv_version,
                "decisions": decisions,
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
                    OkResponse,
                    parse_obj_as(
                        type_=OkResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def sign_off(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[RenderBundle]:
        """
        Owner approves net-new bullets, clearing `needsSignoff` (idempotent). Unblocks export.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[RenderBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/signoff",
            method="POST",
            json={
                "baseVersion": base_version,
                "bulletIds": bullet_ids,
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
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawCvClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_cvs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CvSummary]]:
        """
        Every tailored CV in the workspace, newest first, as lightweight summaries for the dashboard
        list. Scoped to the path workspace (invariant 8); a non-member fails closed in the auth dep,
        never here.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CvSummary]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CvSummary],
                    parse_obj_as(
                        type_=typing.List[CvSummary],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_cv(
        self, workspace_id: str, *, job_spec: JobSpec, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreatedCv]:
        """
        Tailor the workspace's STORED master to the job, run the provenance gate, then persist
        (owner-only). The master is loaded server-side (invariant 2): provenance is grounded in stored
        truth, never client-supplied JSON. 404 if the owner hasn't saved a master yet.

        Parameters
        ----------
        workspace_id : str

        job_spec : JobSpec

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreatedCv]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv",
            method="POST",
            json={
                "jobSpec": convert_and_respect_annotation_metadata(
                    object_=job_spec, annotation=JobSpec, direction="write"
                ),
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
                    CreatedCv,
                    parse_obj_as(
                        type_=CreatedCv,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_from_master(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreatedCv]:
        """
        Build an AI-free **verbatim draft** from the workspace's stored master and persist it
        (owner-only). No provider key needed: every bullet is a verbatim copy of a master highlight, so
        the draft has zero net-new bullets and export is never blocked — the keyless path that closes
        the loop without a key. 404 if no master is stored yet.

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreatedCv]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/from-master",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreatedCv,
                    parse_obj_as(
                        type_=CreatedCv,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def read_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RenderBundle]:
        """
        The `{master, cv}` preview bundle. Not sign-off-gated — preview shows net-new bullets so
        the owner can decide; export (below) is what the sign-off gate blocks.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RenderBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OkResponse]:
        """
        Owner deletes a tailored CV and its dashboard label. Unknown or cross-tenant id → **404**
        (the store filters on `(workspace_id, cv_id)`, so no other tenant's CV is reachable). Returns
        `200 {ok}` (not 204) so the shared `api()` client, which parses every body, doesn't throw.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OkResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OkResponse,
                    parse_obj_as(
                        type_=OkResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def apply_corrections(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        threads: typing.Optional[typing.Sequence[AcceptedThread]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RenderBundle]:
        """
        Owner applies accepted review threads as Corrector rewrites (dec #7). A cheap preflight
        rejects a stale/locked CV **before** the billed LLM; the Claude call then runs OUTSIDE any DB
        transaction (a session-free authoring runner + a committed preflight), and the short critical
        section guards + saves under the lock. v1 corrects only **bullet**-anchored threads (item /
        section / summary are advisory-only); the server trusts the client threads as INPUT only — the
        output structural guard + selective re-ground decide what persists (invariant 2). 404 unknown
        id; 409 stale / locked; 422 a structurally-invalid or blank/oversized correction, or no
        correctable bullet thread; 503 if the Anthropic tier/key is unset (preflight).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        threads : typing.Optional[typing.Sequence[AcceptedThread]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RenderBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/apply",
            method="POST",
            json={
                "baseVersion": base_version,
                "threads": convert_and_respect_annotation_metadata(
                    object_=threads, annotation=typing.Sequence[AcceptedThread], direction="write"
                ),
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
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def edit_bullet(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_id: str,
        text: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RenderBundle]:
        """
        Owner edits one tailored bullet's text. The server re-grounds just that bullet (invariant 2):
        a grounded bullet stays grounded (verbatim→reworded), a net-new bullet stays gated. 422 for an
        unknown bullet id; 409 if the CV was changed concurrently (reload and retry).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_id : str

        text : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RenderBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/edit",
            method="POST",
            json={
                "baseVersion": base_version,
                "bulletId": bullet_id,
                "text": text,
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
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def export_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[RenderBundle]:
        """
        Gate-checked render bundle (invariant 2). 409 with the blocking bullet ids while any net-new
        bullet is unsigned; otherwise the `{master, cv}` cleared for render. Owner-only.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RenderBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/export",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def read_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[SavedReview]]:
        """
        The persisted latest review run for a CV (owner-only), or **200-null** when none is stored
        (ADR 0013). Deliberately NOT 404: the rehydrate probe fires on every workspace mount, and a 404
        would reintroduce the console noise. A stored bundle that no longer validates against the
        current `ReviewBundle` (a schema skew — `CamelModel` is `extra="forbid"`) also reads as
        **200-null** with a warning, so a contract change self-heals as "no review" instead of a 500.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[SavedReview]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[SavedReview],
                    parse_obj_as(
                        type_=typing.Optional[SavedReview],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def review_cv(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReviewBundle]:
        """
        Run the AI review panel over a stored CV (owner-only) — Editor / Fact-Checker / Spotter and,
        when the CV targets a job, the Gatekeeper. The CV + its stored master + `JobSpec` load
        server-side (invariants 2 & 8); the adjudicators read the `TailoredCV` JSON (ADR 0010). A
        no-job draft runs only the job-independent agents (Fact-Checker + Spotter), so `gatekeeper` /
        `editor` stay null. With `Accept: text/event-stream` the panel STREAMS per-agent SSE
        (`AgentStarted` / `AgentReport` / `AgentDone`, terminal `RunDone`); otherwise it blocks and
        returns the full `ReviewBundle`. **Advisory** — nothing here gates export (invariant 2); only
        sign-off does. Provider config (unset tier / missing key) → 503 preflight; a per-agent in-flight
        failure DEGRADES (it lands in `failures` / an `AgentDone(ok=false)`), it never fails the request
        (invariant 5 is met by surfacing it explicitly, not by an HTTP error).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReviewBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review",
            method="POST",
            json={
                "baseVersion": base_version,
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
                    ReviewBundle,
                    parse_obj_as(
                        type_=ReviewBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def clear_review(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OkResponse]:
        """
        Owner clears the persisted review for a CV (the "Clear review" action): wipe the run + its
        per-finding decisions so the panel/diff reset. Idempotent — `delete_review` is 0-row-safe, so a
        second clear (or clearing a never-reviewed CV) is a **200 no-op**, never a 404. Needs a
        commit: `delete_review` rides the caller's transaction (like the GET's orphan-delete).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OkResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OkResponse,
                    parse_obj_as(
                        type_=OkResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_review_decisions(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        cv_version: int,
        decisions: typing.Dict[str, ThreadDecision],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OkResponse]:
        """
        Persist the owner's WHOLE per-finding decisions snapshot for a stored review (owner-only,
        ADR 0013) — whole-snapshot last-write-wins at the same review version (invariant 7). **404**
        (`ReviewNotFound`) if no review is stored; **409** (`ReviewVersionConflict`) if the stored
        review is a different CV version than the client shows (it was re-run since) — the server-side
        defense against a stale writer; **422** if the body is over bounds (≤512 entries, ≤512
        chars/key).

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        cv_version : int

        decisions : typing.Dict[str, ThreadDecision]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OkResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/review/decisions",
            method="PUT",
            json={
                "cvVersion": cv_version,
                "decisions": decisions,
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
                    OkResponse,
                    parse_obj_as(
                        type_=OkResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def sign_off(
        self,
        workspace_id: str,
        cv_id: str,
        *,
        base_version: int,
        bullet_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[RenderBundle]:
        """
        Owner approves net-new bullets, clearing `needsSignoff` (idempotent). Unblocks export.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        base_version : int

        bullet_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[RenderBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/cv/{encode_path_param(cv_id)}/signoff",
            method="POST",
            json={
                "baseVersion": base_version,
                "bulletIds": bullet_ids,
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
                    RenderBundle,
                    parse_obj_as(
                        type_=RenderBundle,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
