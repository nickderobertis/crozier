

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.job import Job
from .types.list_jobs_for_workflow_run_attempt_response import ListJobsForWorkflowRunAttemptResponse
from .types.list_jobs_for_workflow_run_request_filter import ListJobsForWorkflowRunRequestFilter
from .types.list_jobs_for_workflow_run_response import ListJobsForWorkflowRunResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawJobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_jobs_for_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        filter: typing.Optional[ListJobsForWorkflowRunRequestFilter] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListJobsForWorkflowRunResponse]:
        """
        Lists jobs for a workflow run. Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        filter : typing.Optional[ListJobsForWorkflowRunRequestFilter]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListJobsForWorkflowRunResponse]
            Successfully retrieved jobs
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/jobs",
            method="GET",
            params={
                "filter": filter,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListJobsForWorkflowRunResponse,
                    parse_obj_as(
                        type_=ListJobsForWorkflowRunResponse,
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

    def list_jobs_for_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListJobsForWorkflowRunAttemptResponse]:
        """
        Lists jobs for a specific workflow run attempt.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        attempt_number : int
            The attempt number of the workflow run.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListJobsForWorkflowRunAttemptResponse]
            Successfully retrieved jobs
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/attempts/{encode_path_param(attempt_number)}/jobs",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListJobsForWorkflowRunAttemptResponse,
                    parse_obj_as(
                        type_=ListJobsForWorkflowRunAttemptResponse,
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

    def get_job_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Job]:
        """
        Gets a specific job in a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        job_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Job]
            Successfully retrieved job
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Job,
                    parse_obj_as(
                        type_=Job,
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

    def download_job_logs_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Gets a redirect URL to download a plain text file of logs for a workflow job. This link expires after 1 minute.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        job_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/jobs/{encode_path_param(job_id)}/logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def rerun_job_for_workflow_run(
        self,
        owner: str,
        repo: str,
        job_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Re-run a job and its dependent jobs in a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        job_id : int

        enable_debug_logging : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/jobs/{encode_path_param(job_id)}/rerun",
            method="POST",
            json={
                "enable_debug_logging": enable_debug_logging,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_jobs_for_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        filter: typing.Optional[ListJobsForWorkflowRunRequestFilter] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListJobsForWorkflowRunResponse]:
        """
        Lists jobs for a workflow run. Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        filter : typing.Optional[ListJobsForWorkflowRunRequestFilter]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListJobsForWorkflowRunResponse]
            Successfully retrieved jobs
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/jobs",
            method="GET",
            params={
                "filter": filter,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListJobsForWorkflowRunResponse,
                    parse_obj_as(
                        type_=ListJobsForWorkflowRunResponse,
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

    async def list_jobs_for_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListJobsForWorkflowRunAttemptResponse]:
        """
        Lists jobs for a specific workflow run attempt.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        attempt_number : int
            The attempt number of the workflow run.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListJobsForWorkflowRunAttemptResponse]
            Successfully retrieved jobs
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/attempts/{encode_path_param(attempt_number)}/jobs",
            method="GET",
            params={
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListJobsForWorkflowRunAttemptResponse,
                    parse_obj_as(
                        type_=ListJobsForWorkflowRunAttemptResponse,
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

    async def get_job_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Job]:
        """
        Gets a specific job in a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        job_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Job]
            Successfully retrieved job
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/jobs/{encode_path_param(job_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Job,
                    parse_obj_as(
                        type_=Job,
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

    async def download_job_logs_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Gets a redirect URL to download a plain text file of logs for a workflow job. This link expires after 1 minute.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        job_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/jobs/{encode_path_param(job_id)}/logs",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def rerun_job_for_workflow_run(
        self,
        owner: str,
        repo: str,
        job_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Re-run a job and its dependent jobs in a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        job_id : int

        enable_debug_logging : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/jobs/{encode_path_param(job_id)}/rerun",
            method="POST",
            json={
                "enable_debug_logging": enable_debug_logging,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
