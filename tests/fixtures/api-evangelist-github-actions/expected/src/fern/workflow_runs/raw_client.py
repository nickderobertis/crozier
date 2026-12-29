

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.deployment import Deployment
from ..types.environment_approval import EnvironmentApproval
from ..types.pending_deployment import PendingDeployment
from ..types.workflow_run import WorkflowRun
from ..types.workflow_run_usage import WorkflowRunUsage
from .types.list_workflow_runs_for_repo_request_status import ListWorkflowRunsForRepoRequestStatus
from .types.list_workflow_runs_for_repo_response import ListWorkflowRunsForRepoResponse
from .types.review_custom_gates_for_run_request_state import ReviewCustomGatesForRunRequestState
from .types.review_pending_deployments_request_state import ReviewPendingDeploymentsRequestState
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWorkflowRunsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_workflow_runs_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        actor: typing.Optional[str] = None,
        branch: typing.Optional[str] = None,
        event: typing.Optional[str] = None,
        status: typing.Optional[ListWorkflowRunsForRepoRequestStatus] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListWorkflowRunsForRepoResponse]:
        """
        Lists all workflow runs for a repository. Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        actor : typing.Optional[str]

        branch : typing.Optional[str]

        event : typing.Optional[str]

        status : typing.Optional[ListWorkflowRunsForRepoRequestStatus]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListWorkflowRunsForRepoResponse]
            Successfully retrieved workflow runs
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs",
            method="GET",
            params={
                "actor": actor,
                "branch": branch,
                "event": event,
                "status": status,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListWorkflowRunsForRepoResponse,
                    parse_obj_as(
                        type_=ListWorkflowRunsForRepoResponse,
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

    def get_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WorkflowRun]:
        """
        Gets a specific workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowRun]
            Successfully retrieved workflow run
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowRun,
                    parse_obj_as(
                        type_=WorkflowRun,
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

    def delete_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes a specific workflow run. Anyone with write access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}",
            method="DELETE",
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

    def approve_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Approves a workflow run for a pull request from a public fork of a first time contributor.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/approve",
            method="POST",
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

    def get_workflow_run_approvals(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[EnvironmentApproval]]:
        """
        Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[EnvironmentApproval]]
            Successfully retrieved approvals
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/approvals",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EnvironmentApproval],
                    parse_obj_as(
                        type_=typing.List[EnvironmentApproval],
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

    def get_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkflowRun]:
        """
        Gets a specific workflow run attempt.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowRun]
            Successfully retrieved workflow run attempt
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/attempts/{encode_path_param(attempt_number)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowRun,
                    parse_obj_as(
                        type_=WorkflowRun,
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

    def download_workflow_run_attempt_logs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Gets a redirect URL to download an archive of log files for a specific workflow run attempt.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/attempts/{encode_path_param(attempt_number)}/logs",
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

    def cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Cancels a workflow run using its id.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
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

    def review_custom_gates_for_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        environment_name: str,
        state: ReviewCustomGatesForRunRequestState,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Approve or reject custom deployment protection rules for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        environment_name : str

        state : ReviewCustomGatesForRunRequestState

        comment : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/deployment_protection_rule",
            method="POST",
            json={
                "environment_name": environment_name,
                "state": state,
                "comment": comment,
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

    def force_cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Force cancels a workflow run. Use this endpoint to force cancel a workflow run that is not responding to a normal cancel request.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/force-cancel",
            method="POST",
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

    def download_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Gets a redirect URL to download an archive of log files for a workflow run. This link expires after 1 minute.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/logs",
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

    def delete_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes all logs for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/logs",
            method="DELETE",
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

    def get_pending_deployments(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[PendingDeployment]]:
        """
        Get all deployment environments for a workflow run that are waiting for protection rules to pass.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[PendingDeployment]]
            Successfully retrieved pending deployments
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/pending_deployments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PendingDeployment],
                    parse_obj_as(
                        type_=typing.List[PendingDeployment],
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

    def review_pending_deployments(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        environment_ids: typing.Sequence[int],
        state: ReviewPendingDeploymentsRequestState,
        comment: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Deployment]]:
        """
        Approve or reject pending deployments that are waiting on approval by a required reviewer.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        environment_ids : typing.Sequence[int]

        state : ReviewPendingDeploymentsRequestState

        comment : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Deployment]]
            Successfully reviewed pending deployments
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/pending_deployments",
            method="POST",
            json={
                "environment_ids": environment_ids,
                "state": state,
                "comment": comment,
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
                    typing.List[Deployment],
                    parse_obj_as(
                        type_=typing.List[Deployment],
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

    def rerun_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Re-runs your workflow run using its id.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        enable_debug_logging : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/rerun",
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

    def rerun_failed_jobs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Re-run all of the failed jobs and their dependent jobs in a workflow run using the id of the workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        enable_debug_logging : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/rerun-failed-jobs",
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

    def get_workflow_run_usage(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WorkflowRunUsage]:
        """
        Gets the number of billable minutes and total run time for a specific workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WorkflowRunUsage]
            Successfully retrieved workflow run usage
        """
        _response = self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/timing",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowRunUsage,
                    parse_obj_as(
                        type_=WorkflowRunUsage,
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


class AsyncRawWorkflowRunsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_workflow_runs_for_repo(
        self,
        owner: str,
        repo: str,
        *,
        actor: typing.Optional[str] = None,
        branch: typing.Optional[str] = None,
        event: typing.Optional[str] = None,
        status: typing.Optional[ListWorkflowRunsForRepoRequestStatus] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListWorkflowRunsForRepoResponse]:
        """
        Lists all workflow runs for a repository. Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        actor : typing.Optional[str]

        branch : typing.Optional[str]

        event : typing.Optional[str]

        status : typing.Optional[ListWorkflowRunsForRepoRequestStatus]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListWorkflowRunsForRepoResponse]
            Successfully retrieved workflow runs
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs",
            method="GET",
            params={
                "actor": actor,
                "branch": branch,
                "event": event,
                "status": status,
                "per_page": per_page,
                "page": page,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListWorkflowRunsForRepoResponse,
                    parse_obj_as(
                        type_=ListWorkflowRunsForRepoResponse,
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

    async def get_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WorkflowRun]:
        """
        Gets a specific workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowRun]
            Successfully retrieved workflow run
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowRun,
                    parse_obj_as(
                        type_=WorkflowRun,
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

    async def delete_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes a specific workflow run. Anyone with write access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}",
            method="DELETE",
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

    async def approve_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Approves a workflow run for a pull request from a public fork of a first time contributor.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/approve",
            method="POST",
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

    async def get_workflow_run_approvals(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[EnvironmentApproval]]:
        """
        Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[EnvironmentApproval]]
            Successfully retrieved approvals
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/approvals",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EnvironmentApproval],
                    parse_obj_as(
                        type_=typing.List[EnvironmentApproval],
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

    async def get_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WorkflowRun]:
        """
        Gets a specific workflow run attempt.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowRun]
            Successfully retrieved workflow run attempt
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/attempts/{encode_path_param(attempt_number)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowRun,
                    parse_obj_as(
                        type_=WorkflowRun,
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

    async def download_workflow_run_attempt_logs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Gets a redirect URL to download an archive of log files for a specific workflow run attempt.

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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/attempts/{encode_path_param(attempt_number)}/logs",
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

    async def cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Cancels a workflow run using its id.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/cancel",
            method="POST",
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

    async def review_custom_gates_for_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        environment_name: str,
        state: ReviewCustomGatesForRunRequestState,
        comment: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Approve or reject custom deployment protection rules for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        environment_name : str

        state : ReviewCustomGatesForRunRequestState

        comment : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/deployment_protection_rule",
            method="POST",
            json={
                "environment_name": environment_name,
                "state": state,
                "comment": comment,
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

    async def force_cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Force cancels a workflow run. Use this endpoint to force cancel a workflow run that is not responding to a normal cancel request.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/force-cancel",
            method="POST",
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

    async def download_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Gets a redirect URL to download an archive of log files for a workflow run. This link expires after 1 minute.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/logs",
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

    async def delete_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes all logs for a workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/logs",
            method="DELETE",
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

    async def get_pending_deployments(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[PendingDeployment]]:
        """
        Get all deployment environments for a workflow run that are waiting for protection rules to pass.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[PendingDeployment]]
            Successfully retrieved pending deployments
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/pending_deployments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[PendingDeployment],
                    parse_obj_as(
                        type_=typing.List[PendingDeployment],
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

    async def review_pending_deployments(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        environment_ids: typing.Sequence[int],
        state: ReviewPendingDeploymentsRequestState,
        comment: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Deployment]]:
        """
        Approve or reject pending deployments that are waiting on approval by a required reviewer.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        environment_ids : typing.Sequence[int]

        state : ReviewPendingDeploymentsRequestState

        comment : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Deployment]]
            Successfully reviewed pending deployments
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/pending_deployments",
            method="POST",
            json={
                "environment_ids": environment_ids,
                "state": state,
                "comment": comment,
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
                    typing.List[Deployment],
                    parse_obj_as(
                        type_=typing.List[Deployment],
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

    async def rerun_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Re-runs your workflow run using its id.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        enable_debug_logging : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/rerun",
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

    async def rerun_failed_jobs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Re-run all of the failed jobs and their dependent jobs in a workflow run using the id of the workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        enable_debug_logging : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/rerun-failed-jobs",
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

    async def get_workflow_run_usage(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WorkflowRunUsage]:
        """
        Gets the number of billable minutes and total run time for a specific workflow run.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        run_id : int
            The unique identifier of the workflow run.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WorkflowRunUsage]
            Successfully retrieved workflow run usage
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"repos/{encode_path_param(owner)}/{encode_path_param(repo)}/actions/runs/{encode_path_param(run_id)}/timing",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WorkflowRunUsage,
                    parse_obj_as(
                        type_=WorkflowRunUsage,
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
