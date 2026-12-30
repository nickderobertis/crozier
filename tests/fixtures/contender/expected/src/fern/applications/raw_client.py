

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.conflict_error import ConflictError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.application import Application
from ..types.application_summary import ApplicationSummary
from ..types.http_validation_error import HttpValidationError
from ..types.ok_response import OkResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawApplicationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_applications(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ApplicationSummary]]:
        """
        Every tracked application in the workspace, newest first (owner-only; invariant 8).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ApplicationSummary]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ApplicationSummary],
                    parse_obj_as(
                        type_=typing.List[ApplicationSummary],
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

    def apply(
        self,
        workspace_id: str,
        *,
        base_version: int,
        cv_id: str,
        company: typing.Optional[str] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Application]:
        """
        Lock a finished CV against a job and move it to the tracker (owner-only). Enforces the export
        gate (invariant 2): 409 `ExportBlocked` while any net-new bullet is unsigned. 409 `stale` if the
        CV moved since the client read it; 409 `alreadyApplied` if it's already tracked; 422 if no job
        title can be resolved; 404 if the CV doesn't exist in this workspace.

        Parameters
        ----------
        workspace_id : str

        base_version : int

        cv_id : str

        company : typing.Optional[str]

        job_title : typing.Optional[str]

        job_url : typing.Optional[str]

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Application]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications",
            method="POST",
            json={
                "baseVersion": base_version,
                "company": company,
                "cvId": cv_id,
                "jobTitle": job_title,
                "jobUrl": job_url,
                "note": note,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    def get_by_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Optional[ApplicationSummary]]:
        """
        The application tracking this CV as `ApplicationSummary`, or JSON `null` when the CV isn't
        applied (owner-gated) — the workspace calls this on every load/refocus to redirect a locked
        deep-link to the tracker. Returns 200 `null` (not 404) so the probe never logs a red console
        error; a non-member still 403s (invariant 8), and a cross-tenant miss is the same
        information-free `null`.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Optional[ApplicationSummary]]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/by-cv/{encode_path_param(cv_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[ApplicationSummary],
                    parse_obj_as(
                        type_=typing.Optional[ApplicationSummary],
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

    def get_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Application]:
        """
        The full application (job metadata + status timeline) for the owner. 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Application]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    def delete_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OkResponse]:
        """
        Remove a tracked application AND the locked CV it froze (owner-only). Unknown/cross-tenant id
        → 404. Returns `200 {ok}` (not 204) so the shared `api()` client, which parses every body,
        doesn't throw.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OkResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}",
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

    def update_recruiter(
        self,
        workspace_id: str,
        application_id: str,
        *,
        recruiter_email: typing.Optional[str] = OMIT,
        recruiter_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Application]:
        """
        Set the whole recruiter contact (name + email) on an application (owner-only). Both keys are
        required (an omitted key → 422); a non-empty invalid email → 422 (request validation). 404 if
        unknown. Full-replace, last-write-wins (invariant 7).

        Parameters
        ----------
        workspace_id : str

        application_id : str

        recruiter_email : typing.Optional[str]

        recruiter_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Application]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}/recruiter",
            method="PATCH",
            json={
                "recruiterEmail": recruiter_email,
                "recruiterName": recruiter_name,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    def update_stage(
        self,
        workspace_id: str,
        application_id: str,
        *,
        stage: str,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Application]:
        """
        Advance the status pipeline + append a timeline note (owner-only). 422 for a stage not in the
        application's `stages`; 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        stage : str

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Application]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}/stage",
            method="PATCH",
            json={
                "note": note,
                "stage": stage,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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


class AsyncRawApplicationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_applications(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ApplicationSummary]]:
        """
        Every tracked application in the workspace, newest first (owner-only; invariant 8).

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ApplicationSummary]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ApplicationSummary],
                    parse_obj_as(
                        type_=typing.List[ApplicationSummary],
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

    async def apply(
        self,
        workspace_id: str,
        *,
        base_version: int,
        cv_id: str,
        company: typing.Optional[str] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        job_url: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Application]:
        """
        Lock a finished CV against a job and move it to the tracker (owner-only). Enforces the export
        gate (invariant 2): 409 `ExportBlocked` while any net-new bullet is unsigned. 409 `stale` if the
        CV moved since the client read it; 409 `alreadyApplied` if it's already tracked; 422 if no job
        title can be resolved; 404 if the CV doesn't exist in this workspace.

        Parameters
        ----------
        workspace_id : str

        base_version : int

        cv_id : str

        company : typing.Optional[str]

        job_title : typing.Optional[str]

        job_url : typing.Optional[str]

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Application]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications",
            method="POST",
            json={
                "baseVersion": base_version,
                "company": company,
                "cvId": cv_id,
                "jobTitle": job_title,
                "jobUrl": job_url,
                "note": note,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    async def get_by_cv(
        self, workspace_id: str, cv_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Optional[ApplicationSummary]]:
        """
        The application tracking this CV as `ApplicationSummary`, or JSON `null` when the CV isn't
        applied (owner-gated) — the workspace calls this on every load/refocus to redirect a locked
        deep-link to the tracker. Returns 200 `null` (not 404) so the probe never logs a red console
        error; a non-member still 403s (invariant 8), and a cross-tenant miss is the same
        information-free `null`.

        Parameters
        ----------
        workspace_id : str

        cv_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Optional[ApplicationSummary]]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/by-cv/{encode_path_param(cv_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Optional[ApplicationSummary],
                    parse_obj_as(
                        type_=typing.Optional[ApplicationSummary],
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

    async def get_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Application]:
        """
        The full application (job metadata + status timeline) for the owner. 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Application]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    async def delete_application(
        self, workspace_id: str, application_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OkResponse]:
        """
        Remove a tracked application AND the locked CV it froze (owner-only). Unknown/cross-tenant id
        → 404. Returns `200 {ok}` (not 204) so the shared `api()` client, which parses every body,
        doesn't throw.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OkResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}",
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

    async def update_recruiter(
        self,
        workspace_id: str,
        application_id: str,
        *,
        recruiter_email: typing.Optional[str] = OMIT,
        recruiter_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Application]:
        """
        Set the whole recruiter contact (name + email) on an application (owner-only). Both keys are
        required (an omitted key → 422); a non-empty invalid email → 422 (request validation). 404 if
        unknown. Full-replace, last-write-wins (invariant 7).

        Parameters
        ----------
        workspace_id : str

        application_id : str

        recruiter_email : typing.Optional[str]

        recruiter_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Application]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}/recruiter",
            method="PATCH",
            json={
                "recruiterEmail": recruiter_email,
                "recruiterName": recruiter_name,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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

    async def update_stage(
        self,
        workspace_id: str,
        application_id: str,
        *,
        stage: str,
        note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Application]:
        """
        Advance the status pipeline + append a timeline note (owner-only). 422 for a stage not in the
        application's `stages`; 404 if unknown.

        Parameters
        ----------
        workspace_id : str

        application_id : str

        stage : str

        note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Application]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(workspace_id)}/applications/{encode_path_param(application_id)}/stage",
            method="PATCH",
            json={
                "note": note,
                "stage": stage,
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
                    Application,
                    parse_obj_as(
                        type_=Application,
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
