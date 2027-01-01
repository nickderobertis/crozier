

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
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.forbidden_error import ForbiddenError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.precondition_error import PreconditionError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.api_error_response import ApiErrorResponse
from ..types.client_injection_retry_ref import ClientInjectionRetryRef
from ..types.release_workflow_current import ReleaseWorkflowCurrent
from ..types.release_workflow_upload_action_identity import ReleaseWorkflowUploadActionIdentity
from ..types.release_workflow_upload_client import ReleaseWorkflowUploadClient
from ..types.release_workflow_upload_descriptions import ReleaseWorkflowUploadDescriptions
from ..types.release_workflow_upload_duplicates import ReleaseWorkflowUploadDuplicates
from ..types.release_workflow_upload_execution import ReleaseWorkflowUploadExecution
from ..types.release_workflow_upload_feedback_response import ReleaseWorkflowUploadFeedbackResponse
from ..types.release_workflow_upload_image_hosting import ReleaseWorkflowUploadImageHosting
from ..types.release_workflow_upload_media import ReleaseWorkflowUploadMedia
from ..types.release_workflow_upload_preparation import ReleaseWorkflowUploadPreparation
from ..types.release_workflow_upload_source import ReleaseWorkflowUploadSource
from ..types.release_workflow_upload_torrent import ReleaseWorkflowUploadTorrent
from ..types.release_workflow_upload_trackers import ReleaseWorkflowUploadTrackers
from ..types.release_workflow_upload_unattended import ReleaseWorkflowUploadUnattended
from ..types.workflow_authority import WorkflowAuthority
from .types.retry_workflow_uploads_request_retry import RetryWorkflowUploadsRequestRetry
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUploadsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_workflow_upload(
        self,
        *,
        idempotency_key: str,
        source: ReleaseWorkflowUploadSource,
        authority: typing.Optional[WorkflowAuthority] = OMIT,
        client: typing.Optional[ReleaseWorkflowUploadClient] = OMIT,
        descriptions: typing.Optional[ReleaseWorkflowUploadDescriptions] = OMIT,
        duplicates: typing.Optional[ReleaseWorkflowUploadDuplicates] = OMIT,
        execution: typing.Optional[ReleaseWorkflowUploadExecution] = OMIT,
        image_hosting: typing.Optional[ReleaseWorkflowUploadImageHosting] = OMIT,
        media: typing.Optional[ReleaseWorkflowUploadMedia] = OMIT,
        preparation: typing.Optional[ReleaseWorkflowUploadPreparation] = OMIT,
        torrent: typing.Optional[ReleaseWorkflowUploadTorrent] = OMIT,
        trackers: typing.Optional[ReleaseWorkflowUploadTrackers] = OMIT,
        unattended: typing.Optional[ReleaseWorkflowUploadUnattended] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReleaseWorkflowCurrent]:
        """
        Creates one owner-scoped workflow and drives it toward an upload or debug dry-run behind one durable operation.

        Parameters
        ----------
        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        source : ReleaseWorkflowUploadSource

        authority : typing.Optional[WorkflowAuthority]

        client : typing.Optional[ReleaseWorkflowUploadClient]

        descriptions : typing.Optional[ReleaseWorkflowUploadDescriptions]

        duplicates : typing.Optional[ReleaseWorkflowUploadDuplicates]

        execution : typing.Optional[ReleaseWorkflowUploadExecution]

        image_hosting : typing.Optional[ReleaseWorkflowUploadImageHosting]

        media : typing.Optional[ReleaseWorkflowUploadMedia]

        preparation : typing.Optional[ReleaseWorkflowUploadPreparation]

        torrent : typing.Optional[ReleaseWorkflowUploadTorrent]

        trackers : typing.Optional[ReleaseWorkflowUploadTrackers]

        unattended : typing.Optional[ReleaseWorkflowUploadUnattended]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReleaseWorkflowCurrent]
            An idempotent replay returned an already terminal composite upload.
        """
        _response = self._client_wrapper.httpx_client.request(
            "uploads",
            method="POST",
            json={
                "authority": convert_and_respect_annotation_metadata(
                    object_=authority, annotation=typing.Optional[WorkflowAuthority], direction="write"
                ),
                "client": convert_and_respect_annotation_metadata(
                    object_=client, annotation=ReleaseWorkflowUploadClient, direction="write"
                ),
                "descriptions": convert_and_respect_annotation_metadata(
                    object_=descriptions, annotation=ReleaseWorkflowUploadDescriptions, direction="write"
                ),
                "duplicates": convert_and_respect_annotation_metadata(
                    object_=duplicates, annotation=ReleaseWorkflowUploadDuplicates, direction="write"
                ),
                "execution": convert_and_respect_annotation_metadata(
                    object_=execution, annotation=ReleaseWorkflowUploadExecution, direction="write"
                ),
                "imageHosting": convert_and_respect_annotation_metadata(
                    object_=image_hosting, annotation=ReleaseWorkflowUploadImageHosting, direction="write"
                ),
                "media": convert_and_respect_annotation_metadata(
                    object_=media, annotation=ReleaseWorkflowUploadMedia, direction="write"
                ),
                "preparation": convert_and_respect_annotation_metadata(
                    object_=preparation, annotation=ReleaseWorkflowUploadPreparation, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=ReleaseWorkflowUploadSource, direction="write"
                ),
                "torrent": convert_and_respect_annotation_metadata(
                    object_=torrent, annotation=ReleaseWorkflowUploadTorrent, direction="write"
                ),
                "trackers": convert_and_respect_annotation_metadata(
                    object_=trackers, annotation=ReleaseWorkflowUploadTrackers, direction="write"
                ),
                "unattended": convert_and_respect_annotation_metadata(
                    object_=unattended, annotation=typing.Optional[ReleaseWorkflowUploadUnattended], direction="write"
                ),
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
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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

    def submit_workflow_upload_feedback(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        action: ReleaseWorkflowUploadActionIdentity,
        response: ReleaseWorkflowUploadFeedbackResponse,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReleaseWorkflowCurrent]:
        """
        Resolves one exact pending action and starts one new composite operation when more work can proceed.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        action : ReleaseWorkflowUploadActionIdentity

        response : ReleaseWorkflowUploadFeedbackResponse

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReleaseWorkflowCurrent]
            Feedback replay returned an already terminal composite upload.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(workflow_id)}/feedback",
            method="POST",
            json={
                "action": convert_and_respect_annotation_metadata(
                    object_=action, annotation=ReleaseWorkflowUploadActionIdentity, direction="write"
                ),
                "response": convert_and_respect_annotation_metadata(
                    object_=response, annotation=ReleaseWorkflowUploadFeedbackResponse, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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

    def retry_workflow_client_injections(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        retry: ClientInjectionRetryRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReleaseWorkflowCurrent]:
        """
        Retries selected client injections from retained registered tracker artifacts without resubmitting tracker uploads.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        retry : ClientInjectionRetryRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReleaseWorkflowCurrent]
            Workflow state with the non-terminal client-injection retry attached.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(workflow_id)}/uploads/{encode_path_param(result_id)}/client-injections/retry",
            method="POST",
            json={
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=ClientInjectionRetryRef, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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

    def retry_workflow_uploads(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        no_seed: bool,
        retry: RetryWorkflowUploadsRequestRetry,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ReleaseWorkflowCurrent]:
        """
        Starts durable upload retries for selected failed trackers from the route-bound prior result.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        no_seed : bool

        retry : RetryWorkflowUploadsRequestRetry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReleaseWorkflowCurrent]
            Workflow state with the non-terminal upload retry attached.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(workflow_id)}/uploads/{encode_path_param(result_id)}/retry",
            method="POST",
            json={
                "noSeed": no_seed,
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=RetryWorkflowUploadsRequestRetry, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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


class AsyncRawUploadsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_workflow_upload(
        self,
        *,
        idempotency_key: str,
        source: ReleaseWorkflowUploadSource,
        authority: typing.Optional[WorkflowAuthority] = OMIT,
        client: typing.Optional[ReleaseWorkflowUploadClient] = OMIT,
        descriptions: typing.Optional[ReleaseWorkflowUploadDescriptions] = OMIT,
        duplicates: typing.Optional[ReleaseWorkflowUploadDuplicates] = OMIT,
        execution: typing.Optional[ReleaseWorkflowUploadExecution] = OMIT,
        image_hosting: typing.Optional[ReleaseWorkflowUploadImageHosting] = OMIT,
        media: typing.Optional[ReleaseWorkflowUploadMedia] = OMIT,
        preparation: typing.Optional[ReleaseWorkflowUploadPreparation] = OMIT,
        torrent: typing.Optional[ReleaseWorkflowUploadTorrent] = OMIT,
        trackers: typing.Optional[ReleaseWorkflowUploadTrackers] = OMIT,
        unattended: typing.Optional[ReleaseWorkflowUploadUnattended] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReleaseWorkflowCurrent]:
        """
        Creates one owner-scoped workflow and drives it toward an upload or debug dry-run behind one durable operation.

        Parameters
        ----------
        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        source : ReleaseWorkflowUploadSource

        authority : typing.Optional[WorkflowAuthority]

        client : typing.Optional[ReleaseWorkflowUploadClient]

        descriptions : typing.Optional[ReleaseWorkflowUploadDescriptions]

        duplicates : typing.Optional[ReleaseWorkflowUploadDuplicates]

        execution : typing.Optional[ReleaseWorkflowUploadExecution]

        image_hosting : typing.Optional[ReleaseWorkflowUploadImageHosting]

        media : typing.Optional[ReleaseWorkflowUploadMedia]

        preparation : typing.Optional[ReleaseWorkflowUploadPreparation]

        torrent : typing.Optional[ReleaseWorkflowUploadTorrent]

        trackers : typing.Optional[ReleaseWorkflowUploadTrackers]

        unattended : typing.Optional[ReleaseWorkflowUploadUnattended]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReleaseWorkflowCurrent]
            An idempotent replay returned an already terminal composite upload.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "uploads",
            method="POST",
            json={
                "authority": convert_and_respect_annotation_metadata(
                    object_=authority, annotation=typing.Optional[WorkflowAuthority], direction="write"
                ),
                "client": convert_and_respect_annotation_metadata(
                    object_=client, annotation=ReleaseWorkflowUploadClient, direction="write"
                ),
                "descriptions": convert_and_respect_annotation_metadata(
                    object_=descriptions, annotation=ReleaseWorkflowUploadDescriptions, direction="write"
                ),
                "duplicates": convert_and_respect_annotation_metadata(
                    object_=duplicates, annotation=ReleaseWorkflowUploadDuplicates, direction="write"
                ),
                "execution": convert_and_respect_annotation_metadata(
                    object_=execution, annotation=ReleaseWorkflowUploadExecution, direction="write"
                ),
                "imageHosting": convert_and_respect_annotation_metadata(
                    object_=image_hosting, annotation=ReleaseWorkflowUploadImageHosting, direction="write"
                ),
                "media": convert_and_respect_annotation_metadata(
                    object_=media, annotation=ReleaseWorkflowUploadMedia, direction="write"
                ),
                "preparation": convert_and_respect_annotation_metadata(
                    object_=preparation, annotation=ReleaseWorkflowUploadPreparation, direction="write"
                ),
                "source": convert_and_respect_annotation_metadata(
                    object_=source, annotation=ReleaseWorkflowUploadSource, direction="write"
                ),
                "torrent": convert_and_respect_annotation_metadata(
                    object_=torrent, annotation=ReleaseWorkflowUploadTorrent, direction="write"
                ),
                "trackers": convert_and_respect_annotation_metadata(
                    object_=trackers, annotation=ReleaseWorkflowUploadTrackers, direction="write"
                ),
                "unattended": convert_and_respect_annotation_metadata(
                    object_=unattended, annotation=typing.Optional[ReleaseWorkflowUploadUnattended], direction="write"
                ),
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
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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

    async def submit_workflow_upload_feedback(
        self,
        workflow_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        action: ReleaseWorkflowUploadActionIdentity,
        response: ReleaseWorkflowUploadFeedbackResponse,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReleaseWorkflowCurrent]:
        """
        Resolves one exact pending action and starts one new composite operation when more work can proceed.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        action : ReleaseWorkflowUploadActionIdentity

        response : ReleaseWorkflowUploadFeedbackResponse

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReleaseWorkflowCurrent]
            Feedback replay returned an already terminal composite upload.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(workflow_id)}/feedback",
            method="POST",
            json={
                "action": convert_and_respect_annotation_metadata(
                    object_=action, annotation=ReleaseWorkflowUploadActionIdentity, direction="write"
                ),
                "response": convert_and_respect_annotation_metadata(
                    object_=response, annotation=ReleaseWorkflowUploadFeedbackResponse, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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

    async def retry_workflow_client_injections(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        retry: ClientInjectionRetryRef,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReleaseWorkflowCurrent]:
        """
        Retries selected client injections from retained registered tracker artifacts without resubmitting tracker uploads.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        retry : ClientInjectionRetryRef

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReleaseWorkflowCurrent]
            Workflow state with the non-terminal client-injection retry attached.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(workflow_id)}/uploads/{encode_path_param(result_id)}/client-injections/retry",
            method="POST",
            json={
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=ClientInjectionRetryRef, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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

    async def retry_workflow_uploads(
        self,
        workflow_id: str,
        result_id: str,
        *,
        if_match: str,
        idempotency_key: str,
        no_seed: bool,
        retry: RetryWorkflowUploadsRequestRetry,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ReleaseWorkflowCurrent]:
        """
        Starts durable upload retries for selected failed trackers from the route-bound prior result.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        result_id : str
            Route-bound prior upload-result identifier.

        if_match : str
            Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.

        idempotency_key : str
            One stable key per logical mutation. Reuse it only when retrying that same logical request.

        no_seed : bool

        retry : RetryWorkflowUploadsRequestRetry

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReleaseWorkflowCurrent]
            Workflow state with the non-terminal upload retry attached.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workflows/{encode_path_param(workflow_id)}/uploads/{encode_path_param(result_id)}/retry",
            method="POST",
            json={
                "noSeed": no_seed,
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=RetryWorkflowUploadsRequestRetry, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
                "If-Match": str(if_match) if if_match is not None else None,
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReleaseWorkflowCurrent,
                    parse_obj_as(
                        type_=ReleaseWorkflowCurrent,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ApiErrorResponse,
                        parse_obj_as(
                            type_=ApiErrorResponse,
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
