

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
from ..errors.unauthorized_error import UnauthorizedError
from ..types.htc_job import HtcJob
from ..types.htc_job_submit_request import HtcJobSubmitRequest
from ..types.rescale_job_status import RescaleJobStatus
from ..types.view_type import ViewType
from .types.get_htc_projects_project_id_tasks_task_id_jobs_job_id_events_response import (
    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse,
)
from .types.get_htc_projects_project_id_tasks_task_id_jobs_job_id_logs_request_sort import (
    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort,
)
from .types.get_htc_projects_project_id_tasks_task_id_jobs_job_id_logs_response import (
    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse,
)
from .types.get_htc_projects_project_id_tasks_task_id_jobs_response import (
    GetHtcProjectsProjectIdTasksTaskIdJobsResponse,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawJobResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_jobs_for_a_task(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        job_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        status: typing.Optional[RescaleJobStatus] = None,
        view_type: typing.Optional[ViewType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsResponse]:
        """
        This endpoint will get all jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

        job_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        status : typing.Optional[RescaleJobStatus]

        view_type : typing.Optional[ViewType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsResponse]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs",
            method="GET",
            params={
                "group": group,
                "jobId": job_id,
                "pageIndex": page_index,
                "pageSize": page_size,
                "status": status,
                "viewType": view_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHtcProjectsProjectIdTasksTaskIdJobsResponse,
                    parse_obj_as(
                        type_=GetHtcProjectsProjectIdTasksTaskIdJobsResponse,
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

    def submit_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        request: typing.Sequence[HtcJobSubmitRequest],
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[HtcJobSubmitRequest]]:
        """
        This endpoint will submit a batch of jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        request : typing.Sequence[HtcJobSubmitRequest]

        group : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[HtcJobSubmitRequest]]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/batch",
            method="POST",
            params={
                "group": group,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[HtcJobSubmitRequest], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcJobSubmitRequest],
                    parse_obj_as(
                        type_=typing.List[HtcJobSubmitRequest],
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

    def cancel_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        This endpoint will attempt to cancel submitted jobs.

        Note a 200 response status code does not mean all jobs were cancelled.

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/cancel",
            method="POST",
            params={
                "group": group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def get_job(
        self, project_id: str, task_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HtcJob]:
        """
        This endpoint will get a job by id

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HtcJob]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcJob,
                    parse_obj_as(
                        type_=HtcJob,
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

    def get_job_events(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse]:
        """
        This endpoint will get events for a job

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/{encode_path_param(job_id)}/events",
            method="GET",
            params={
                "pageIndex": page_index,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse,
                    parse_obj_as(
                        type_=GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse,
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

    def get_job_logs(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        sort: typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse]:
        """
        This endpoint will get job logs

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]
            Maximum value: 10000

        sort : typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort]
            Sort order

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/{encode_path_param(job_id)}/logs",
            method="GET",
            params={
                "pageIndex": page_index,
                "pageSize": page_size,
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse,
                    parse_obj_as(
                        type_=GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse,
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


class AsyncRawJobResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_jobs_for_a_task(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        job_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        status: typing.Optional[RescaleJobStatus] = None,
        view_type: typing.Optional[ViewType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsResponse]:
        """
        This endpoint will get all jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

        job_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        status : typing.Optional[RescaleJobStatus]

        view_type : typing.Optional[ViewType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsResponse]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs",
            method="GET",
            params={
                "group": group,
                "jobId": job_id,
                "pageIndex": page_index,
                "pageSize": page_size,
                "status": status,
                "viewType": view_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHtcProjectsProjectIdTasksTaskIdJobsResponse,
                    parse_obj_as(
                        type_=GetHtcProjectsProjectIdTasksTaskIdJobsResponse,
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

    async def submit_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        request: typing.Sequence[HtcJobSubmitRequest],
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[HtcJobSubmitRequest]]:
        """
        This endpoint will submit a batch of jobs for a task

        Parameters
        ----------
        project_id : str

        task_id : str

        request : typing.Sequence[HtcJobSubmitRequest]

        group : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[HtcJobSubmitRequest]]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/batch",
            method="POST",
            params={
                "group": group,
            },
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[HtcJobSubmitRequest], direction="write"
            ),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[HtcJobSubmitRequest],
                    parse_obj_as(
                        type_=typing.List[HtcJobSubmitRequest],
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

    async def cancel_jobs(
        self,
        project_id: str,
        task_id: str,
        *,
        group: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        This endpoint will attempt to cancel submitted jobs.

        Note a 200 response status code does not mean all jobs were cancelled.

        Parameters
        ----------
        project_id : str

        task_id : str

        group : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/cancel",
            method="POST",
            params={
                "group": group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def get_job(
        self, project_id: str, task_id: str, job_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HtcJob]:
        """
        This endpoint will get a job by id

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HtcJob]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HtcJob,
                    parse_obj_as(
                        type_=HtcJob,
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

    async def get_job_events(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse]:
        """
        This endpoint will get events for a job

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/{encode_path_param(job_id)}/events",
            method="GET",
            params={
                "pageIndex": page_index,
                "pageSize": page_size,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse,
                    parse_obj_as(
                        type_=GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse,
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

    async def get_job_logs(
        self,
        project_id: str,
        task_id: str,
        job_id: str,
        *,
        page_index: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        sort: typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse]:
        """
        This endpoint will get job logs

        Parameters
        ----------
        project_id : str

        task_id : str

        job_id : str

        page_index : typing.Optional[str]

        page_size : typing.Optional[int]
            Maximum value: 10000

        sort : typing.Optional[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsRequestSort]
            Sort order

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"htc/projects/{encode_path_param(project_id)}/tasks/{encode_path_param(task_id)}/jobs/{encode_path_param(job_id)}/logs",
            method="GET",
            params={
                "pageIndex": page_index,
                "pageSize": page_size,
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse,
                    parse_obj_as(
                        type_=GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse,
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
