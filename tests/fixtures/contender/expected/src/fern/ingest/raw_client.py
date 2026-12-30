

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.apply_result import ApplyResult
from ..types.bulk_decide_item import BulkDecideItem
from ..types.http_validation_error import HttpValidationError
from ..types.ingest_source_type import IngestSourceType
from ..types.ingestion_run import IngestionRun
from ..types.ingestion_run_bundle import IngestionRunBundle
from ..types.proposal_action import ProposalAction
from ..types.proposal_content import ProposalContent
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawIngestClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_ingest_runs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[IngestionRun]]:
        """
        Runs newest-first — the recovery / history surface (a dropped upload is reachable here).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[IngestionRun]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[IngestionRun],
                    parse_obj_as(
                        type_=typing.List[IngestionRun],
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

    def start_ingest(
        self,
        workspace_id: str,
        *,
        text: str,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IngestionRunBundle]:
        """
        Paste a CV / LinkedIn document → run the Extractor → reviewable net-new proposals. With
        `Accept: text/event-stream` the same synchronous run is streamed as per-agent SSE progress
        (ending in `RunDone{resultRef}`, then the client reloads the bundle); otherwise it blocks and
        returns the bundle. See `_prepare_run` / `_execute_run` for the run-row-first / mark-failed /
        409 / 503 semantics.

        Parameters
        ----------
        workspace_id : str

        text : str

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest",
            method="POST",
            json={
                "sourceType": source_type,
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
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    def start_ingest_file(
        self,
        workspace_id: str,
        *,
        file: core.File,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IngestionRunBundle]:
        """
        Upload a PDF (a CV, or a LinkedIn 'Save to PDF' export) → extract natively via Claude's
        document block (ADR 0007) → reviewable net-new proposals. pypdf supplies the stored text copy
        and the byte/page guard (413/422); the run then proceeds as the paste path (with the native
        text-only fallback), blocking or — with `Accept: text/event-stream` — streamed as SSE progress.
        Owner-only; `sourceType=pasted` belongs to the text route (422).

        Parameters
        ----------
        workspace_id : str

        file : core.File
            See core.File for more documentation

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/file",
            method="POST",
            data={
                "sourceType": source_type,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    def get_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IngestionRunBundle]:
        """
        The run + proposals (reload-safe, deep-linkable). Unknown / cross-tenant id → 404.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    def apply_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ApplyResult]:
        """
        Apply the accepted proposals to the master under the advisory lock. 409 if the master changed
        since the run started (staleness); 422 if the result isn't a valid master (e.g. first-run
        identity
        incomplete); partial — conflicts are reported, the rest still lands.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApplyResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/apply",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplyResult,
                    parse_obj_as(
                        type_=ApplyResult,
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

    def bulk_decide_proposals(
        self,
        workspace_id: str,
        run_id: str,
        *,
        action: ProposalAction,
        items: typing.Sequence[BulkDecideItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IngestionRunBundle]:
        """
        Bulk accept/decline. The server only flips proposals that are genuinely still pending, and on
        accept ("Add all new items") only `net-new` ones — so the client's list can't widen the gate
        (invariant 2). Unknown id → 404; an enrich/correction in an accept → 422; stale item → 409.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        action : ProposalAction

        items : typing.Sequence[BulkDecideItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/decide",
            method="POST",
            json={
                "action": action,
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[BulkDecideItem], direction="write"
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
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    def discard_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[IngestionRun]:
        """
        Abandon a run — the escape hatch from a wedged/unwanted run, freeing the workspace.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IngestionRun]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/discard",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IngestionRun,
                    parse_obj_as(
                        type_=IngestionRun,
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

    def decide_proposal(
        self,
        workspace_id: str,
        run_id: str,
        proposal_id: str,
        *,
        action: ProposalAction,
        base_version: int,
        edited: typing.Optional[ProposalContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IngestionRunBundle]:
        """
        Accept / decline / edit one proposal (optimistic-locked on its version → 409 if stale).

        Parameters
        ----------
        workspace_id : str

        run_id : str

        proposal_id : str

        action : ProposalAction

        base_version : int

        edited : typing.Optional[ProposalContent]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/proposals/{encode_path_param(proposal_id)}",
            method="POST",
            json={
                "action": action,
                "baseVersion": base_version,
                "edited": convert_and_respect_annotation_metadata(
                    object_=edited, annotation=typing.Optional[ProposalContent], direction="write"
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
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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


class AsyncRawIngestClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_ingest_runs(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[IngestionRun]]:
        """
        Runs newest-first — the recovery / history surface (a dropped upload is reachable here).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[IngestionRun]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[IngestionRun],
                    parse_obj_as(
                        type_=typing.List[IngestionRun],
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

    async def start_ingest(
        self,
        workspace_id: str,
        *,
        text: str,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IngestionRunBundle]:
        """
        Paste a CV / LinkedIn document → run the Extractor → reviewable net-new proposals. With
        `Accept: text/event-stream` the same synchronous run is streamed as per-agent SSE progress
        (ending in `RunDone{resultRef}`, then the client reloads the bundle); otherwise it blocks and
        returns the bundle. See `_prepare_run` / `_execute_run` for the run-row-first / mark-failed /
        409 / 503 semantics.

        Parameters
        ----------
        workspace_id : str

        text : str

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest",
            method="POST",
            json={
                "sourceType": source_type,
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
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    async def start_ingest_file(
        self,
        workspace_id: str,
        *,
        file: core.File,
        source_type: typing.Optional[IngestSourceType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IngestionRunBundle]:
        """
        Upload a PDF (a CV, or a LinkedIn 'Save to PDF' export) → extract natively via Claude's
        document block (ADR 0007) → reviewable net-new proposals. pypdf supplies the stored text copy
        and the byte/page guard (413/422); the run then proceeds as the paste path (with the native
        text-only fallback), blocking or — with `Accept: text/event-stream` — streamed as SSE progress.
        Owner-only; `sourceType=pasted` belongs to the text route (422).

        Parameters
        ----------
        workspace_id : str

        file : core.File
            See core.File for more documentation

        source_type : typing.Optional[IngestSourceType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/file",
            method="POST",
            data={
                "sourceType": source_type,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    async def get_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IngestionRunBundle]:
        """
        The run + proposals (reload-safe, deep-linkable). Unknown / cross-tenant id → 404.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    async def apply_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ApplyResult]:
        """
        Apply the accepted proposals to the master under the advisory lock. 409 if the master changed
        since the run started (staleness); 422 if the result isn't a valid master (e.g. first-run
        identity
        incomplete); partial — conflicts are reported, the rest still lands.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApplyResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/apply",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApplyResult,
                    parse_obj_as(
                        type_=ApplyResult,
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

    async def bulk_decide_proposals(
        self,
        workspace_id: str,
        run_id: str,
        *,
        action: ProposalAction,
        items: typing.Sequence[BulkDecideItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IngestionRunBundle]:
        """
        Bulk accept/decline. The server only flips proposals that are genuinely still pending, and on
        accept ("Add all new items") only `net-new` ones — so the client's list can't widen the gate
        (invariant 2). Unknown id → 404; an enrich/correction in an accept → 422; stale item → 409.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        action : ProposalAction

        items : typing.Sequence[BulkDecideItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/decide",
            method="POST",
            json={
                "action": action,
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[BulkDecideItem], direction="write"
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
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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

    async def discard_ingest_run(
        self, workspace_id: str, run_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[IngestionRun]:
        """
        Abandon a run — the escape hatch from a wedged/unwanted run, freeing the workspace.

        Parameters
        ----------
        workspace_id : str

        run_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IngestionRun]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/discard",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IngestionRun,
                    parse_obj_as(
                        type_=IngestionRun,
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

    async def decide_proposal(
        self,
        workspace_id: str,
        run_id: str,
        proposal_id: str,
        *,
        action: ProposalAction,
        base_version: int,
        edited: typing.Optional[ProposalContent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IngestionRunBundle]:
        """
        Accept / decline / edit one proposal (optimistic-locked on its version → 409 if stale).

        Parameters
        ----------
        workspace_id : str

        run_id : str

        proposal_id : str

        action : ProposalAction

        base_version : int

        edited : typing.Optional[ProposalContent]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IngestionRunBundle]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/ingest/{encode_path_param(run_id)}/proposals/{encode_path_param(proposal_id)}",
            method="POST",
            json={
                "action": action,
                "baseVersion": base_version,
                "edited": convert_and_respect_annotation_metadata(
                    object_=edited, annotation=typing.Optional[ProposalContent], direction="write"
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
                    IngestionRunBundle,
                    parse_obj_as(
                        type_=IngestionRunBundle,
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
