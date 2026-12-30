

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.export_job_status import ExportJobStatus
from ..types.submission import Submission
from ..types.submission_attribution import SubmissionAttribution
from ..types.submission_meta import SubmissionMeta
from .types.delete_open_forms_id_submissions_submission_id_response import (
    DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
)
from .types.get_open_forms_id_submissions_request_status import GetOpenFormsIdSubmissionsRequestStatus
from .types.get_open_forms_id_submissions_response import GetOpenFormsIdSubmissionsResponse
from .types.post_forms_slug_answer_response import PostFormsSlugAnswerResponse
from .types.post_open_forms_id_submissions_export_response import PostOpenFormsIdSubmissionsExportResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSubmissionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_submission(
        self,
        slug: str,
        *,
        completion_time: typing.Optional[float] = OMIT,
        is_partial: typing.Optional[bool] = OMIT,
        tracking_parameters: typing.Optional[SubmissionAttribution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostFormsSlugAnswerResponse]:
        """
        Create a new submission for a form. Public endpoint - no authentication required.

        Parameters
        ----------
        slug : str

        completion_time : typing.Optional[float]
            Time in seconds it took to complete the form

        is_partial : typing.Optional[bool]
            If you want to submit your form as partial

        tracking_parameters : typing.Optional[SubmissionAttribution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostFormsSlugAnswerResponse]
            Form submission saved successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"forms/{encode_path_param(slug)}/answer",
            method="POST",
            json={
                "completion_time": completion_time,
                "is_partial": is_partial,
                "tracking_parameters": convert_and_respect_annotation_metadata(
                    object_=tracking_parameters, annotation=SubmissionAttribution, direction="write"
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
                    PostFormsSlugAnswerResponse,
                    parse_obj_as(
                        type_=PostFormsSlugAnswerResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def list_submissions(
        self,
        id: float,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        search: typing.Optional[str] = None,
        status: typing.Optional[GetOpenFormsIdSubmissionsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetOpenFormsIdSubmissionsResponse]:
        """
        Requires `forms-read`. Supports pagination, search, and status filtering.

        Parameters
        ----------
        id : float

        page : typing.Optional[float]
            Pagination page number

        per_page : typing.Optional[float]
            Number of results per page

        search : typing.Optional[str]
            Search term to filter submissions by field values

        status : typing.Optional[GetOpenFormsIdSubmissionsRequestStatus]
            Filter by submission status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetOpenFormsIdSubmissionsResponse]
            Successful
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions",
            method="GET",
            params={
                "page": page,
                "per_page": per_page,
                "search": search,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOpenFormsIdSubmissionsResponse,
                    parse_obj_as(
                        type_=GetOpenFormsIdSubmissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def export_submissions_csv(
        self, id: float, *, columns: typing.Dict[str, bool], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostOpenFormsIdSubmissionsExportResponse]:
        """
        Export submissions as CSV. Large exports are processed asynchronously. Requires `forms-read`.

        Parameters
        ----------
        id : float

        columns : typing.Dict[str, bool]
            Object mapping field IDs, system columns, or namespaced attribution columns (for example meta.attribution.utm_source) to booleans.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostOpenFormsIdSubmissionsExportResponse]
            Synchronous export (CSV file) or asynchronous export (job status)
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions/export",
            method="POST",
            json={
                "columns": columns,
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
                    PostOpenFormsIdSubmissionsExportResponse,
                    parse_obj_as(
                        type_=PostOpenFormsIdSubmissionsExportResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def check_export_status(
        self, id: float, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ExportJobStatus]:
        """
        Check the status of an asynchronous export job. Requires `forms-read`.

        Parameters
        ----------
        id : float

        job_id : str
            Export job identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExportJobStatus]
            Export job status
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions/export/{encode_path_param(job_id)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExportJobStatus,
                    parse_obj_as(
                        type_=ExportJobStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_submission(
        self,
        id_: float,
        submission_id: float,
        *,
        id: typing.Optional[float] = OMIT,
        form_id: typing.Optional[float] = OMIT,
        completion_time: typing.Optional[float] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        meta: typing.Optional[SubmissionMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Submission]:
        """
        Update a submission. Requires `forms-write` ability.

        Parameters
        ----------
        id_ : float

        submission_id : float

        id : typing.Optional[float]
            Unique submission ID

        form_id : typing.Optional[float]
            ID of the parent form

        completion_time : typing.Optional[float]
            Time taken to complete the form in seconds

        data : typing.Optional[typing.Dict[str, typing.Any]]
            Contains form field responses plus metadata (status, created_at, id)

        meta : typing.Optional[SubmissionMeta]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Submission]
            Updated
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id_)}/submissions/{encode_path_param(submission_id)}",
            method="PUT",
            json={
                "id": id,
                "form_id": form_id,
                "completion_time": completion_time,
                "data": data,
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=SubmissionMeta, direction="write"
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
                    Submission,
                    parse_obj_as(
                        type_=Submission,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_submission(
        self, id: float, submission_id: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteOpenFormsIdSubmissionsSubmissionIdResponse]:
        """
        Requires `forms-write`.

        Parameters
        ----------
        id : float
            The ID of the form.

        submission_id : float
            The ID of the submission to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteOpenFormsIdSubmissionsSubmissionIdResponse]
            Successful
        """
        _response = self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions/{encode_path_param(submission_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
                    parse_obj_as(
                        type_=DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSubmissionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_submission(
        self,
        slug: str,
        *,
        completion_time: typing.Optional[float] = OMIT,
        is_partial: typing.Optional[bool] = OMIT,
        tracking_parameters: typing.Optional[SubmissionAttribution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostFormsSlugAnswerResponse]:
        """
        Create a new submission for a form. Public endpoint - no authentication required.

        Parameters
        ----------
        slug : str

        completion_time : typing.Optional[float]
            Time in seconds it took to complete the form

        is_partial : typing.Optional[bool]
            If you want to submit your form as partial

        tracking_parameters : typing.Optional[SubmissionAttribution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostFormsSlugAnswerResponse]
            Form submission saved successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"forms/{encode_path_param(slug)}/answer",
            method="POST",
            json={
                "completion_time": completion_time,
                "is_partial": is_partial,
                "tracking_parameters": convert_and_respect_annotation_metadata(
                    object_=tracking_parameters, annotation=SubmissionAttribution, direction="write"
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
                    PostFormsSlugAnswerResponse,
                    parse_obj_as(
                        type_=PostFormsSlugAnswerResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def list_submissions(
        self,
        id: float,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        search: typing.Optional[str] = None,
        status: typing.Optional[GetOpenFormsIdSubmissionsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetOpenFormsIdSubmissionsResponse]:
        """
        Requires `forms-read`. Supports pagination, search, and status filtering.

        Parameters
        ----------
        id : float

        page : typing.Optional[float]
            Pagination page number

        per_page : typing.Optional[float]
            Number of results per page

        search : typing.Optional[str]
            Search term to filter submissions by field values

        status : typing.Optional[GetOpenFormsIdSubmissionsRequestStatus]
            Filter by submission status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetOpenFormsIdSubmissionsResponse]
            Successful
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions",
            method="GET",
            params={
                "page": page,
                "per_page": per_page,
                "search": search,
                "status": status,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetOpenFormsIdSubmissionsResponse,
                    parse_obj_as(
                        type_=GetOpenFormsIdSubmissionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def export_submissions_csv(
        self, id: float, *, columns: typing.Dict[str, bool], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostOpenFormsIdSubmissionsExportResponse]:
        """
        Export submissions as CSV. Large exports are processed asynchronously. Requires `forms-read`.

        Parameters
        ----------
        id : float

        columns : typing.Dict[str, bool]
            Object mapping field IDs, system columns, or namespaced attribution columns (for example meta.attribution.utm_source) to booleans.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostOpenFormsIdSubmissionsExportResponse]
            Synchronous export (CSV file) or asynchronous export (job status)
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions/export",
            method="POST",
            json={
                "columns": columns,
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
                    PostOpenFormsIdSubmissionsExportResponse,
                    parse_obj_as(
                        type_=PostOpenFormsIdSubmissionsExportResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def check_export_status(
        self, id: float, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ExportJobStatus]:
        """
        Check the status of an asynchronous export job. Requires `forms-read`.

        Parameters
        ----------
        id : float

        job_id : str
            Export job identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExportJobStatus]
            Export job status
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions/export/{encode_path_param(job_id)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExportJobStatus,
                    parse_obj_as(
                        type_=ExportJobStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_submission(
        self,
        id_: float,
        submission_id: float,
        *,
        id: typing.Optional[float] = OMIT,
        form_id: typing.Optional[float] = OMIT,
        completion_time: typing.Optional[float] = OMIT,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        meta: typing.Optional[SubmissionMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Submission]:
        """
        Update a submission. Requires `forms-write` ability.

        Parameters
        ----------
        id_ : float

        submission_id : float

        id : typing.Optional[float]
            Unique submission ID

        form_id : typing.Optional[float]
            ID of the parent form

        completion_time : typing.Optional[float]
            Time taken to complete the form in seconds

        data : typing.Optional[typing.Dict[str, typing.Any]]
            Contains form field responses plus metadata (status, created_at, id)

        meta : typing.Optional[SubmissionMeta]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Submission]
            Updated
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id_)}/submissions/{encode_path_param(submission_id)}",
            method="PUT",
            json={
                "id": id,
                "form_id": form_id,
                "completion_time": completion_time,
                "data": data,
                "meta": convert_and_respect_annotation_metadata(
                    object_=meta, annotation=SubmissionMeta, direction="write"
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
                    Submission,
                    parse_obj_as(
                        type_=Submission,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_submission(
        self, id: float, submission_id: float, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteOpenFormsIdSubmissionsSubmissionIdResponse]:
        """
        Requires `forms-write`.

        Parameters
        ----------
        id : float
            The ID of the form.

        submission_id : float
            The ID of the submission to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteOpenFormsIdSubmissionsSubmissionIdResponse]
            Successful
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"open/forms/{encode_path_param(id)}/submissions/{encode_path_param(submission_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
                    parse_obj_as(
                        type_=DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
