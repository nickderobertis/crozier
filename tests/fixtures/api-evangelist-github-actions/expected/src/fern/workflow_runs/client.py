

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.deployment import Deployment
from ..types.environment_approval import EnvironmentApproval
from ..types.pending_deployment import PendingDeployment
from ..types.workflow_run import WorkflowRun
from ..types.workflow_run_usage import WorkflowRunUsage
from .raw_client import AsyncRawWorkflowRunsClient, RawWorkflowRunsClient
from .types.list_workflow_runs_for_repo_request_status import ListWorkflowRunsForRepoRequestStatus
from .types.list_workflow_runs_for_repo_response import ListWorkflowRunsForRepoResponse
from .types.review_custom_gates_for_run_request_state import ReviewCustomGatesForRunRequestState
from .types.review_pending_deployments_request_state import ReviewPendingDeploymentsRequestState


OMIT = typing.cast(typing.Any, ...)


class WorkflowRunsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkflowRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkflowRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkflowRunsClient
        """
        return self._raw_client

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
    ) -> ListWorkflowRunsForRepoResponse:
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
        ListWorkflowRunsForRepoResponse
            Successfully retrieved workflow runs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.list_workflow_runs_for_repo(
            owner="owner",
            repo="repo",
            actor="example_value",
            branch="example_value",
            event="example_value",
        )
        """
        _response = self._raw_client.list_workflow_runs_for_repo(
            owner,
            repo,
            actor=actor,
            branch=branch,
            event=event,
            status=status,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data

    def get_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkflowRun:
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
        WorkflowRun
            Successfully retrieved workflow run

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.get_workflow_run(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.get_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

    def delete_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.delete_workflow_run(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.delete_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

    def approve_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.approve_workflow_run(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.approve_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

    def get_workflow_run_approvals(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EnvironmentApproval]:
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
        typing.List[EnvironmentApproval]
            Successfully retrieved approvals

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.get_workflow_run_approvals(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.get_workflow_run_approvals(owner, repo, run_id, request_options=request_options)
        return _response.data

    def get_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowRun:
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
        WorkflowRun
            Successfully retrieved workflow run attempt

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.get_workflow_run_attempt(
            owner="owner",
            repo="repo",
            run_id=1,
            attempt_number=1,
        )
        """
        _response = self._raw_client.get_workflow_run_attempt(
            owner, repo, run_id, attempt_number, request_options=request_options
        )
        return _response.data

    def download_workflow_run_attempt_logs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.download_workflow_run_attempt_logs(
            owner="owner",
            repo="repo",
            run_id=1,
            attempt_number=1,
        )
        """
        _response = self._raw_client.download_workflow_run_attempt_logs(
            owner, repo, run_id, attempt_number, request_options=request_options
        )
        return _response.data

    def cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.cancel_workflow_run(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.cancel_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern.workflow_runs import ReviewCustomGatesForRunRequestState

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.review_custom_gates_for_run(
            owner="owner",
            repo="repo",
            run_id=1,
            environment_name="example_value",
            state=ReviewCustomGatesForRunRequestState.APPROVED,
            comment="example_value",
        )
        """
        _response = self._raw_client.review_custom_gates_for_run(
            owner,
            repo,
            run_id,
            environment_name=environment_name,
            state=state,
            comment=comment,
            request_options=request_options,
        )
        return _response.data

    def force_cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.force_cancel_workflow_run(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.force_cancel_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

    def download_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.download_workflow_run_logs(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.download_workflow_run_logs(owner, repo, run_id, request_options=request_options)
        return _response.data

    def delete_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.delete_workflow_run_logs(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.delete_workflow_run_logs(owner, repo, run_id, request_options=request_options)
        return _response.data

    def get_pending_deployments(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PendingDeployment]:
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
        typing.List[PendingDeployment]
            Successfully retrieved pending deployments

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.get_pending_deployments(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.get_pending_deployments(owner, repo, run_id, request_options=request_options)
        return _response.data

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
    ) -> typing.List[Deployment]:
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
        typing.List[Deployment]
            Successfully reviewed pending deployments

        Examples
        --------
        from fern.workflow_runs import ReviewPendingDeploymentsRequestState

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.review_pending_deployments(
            owner="owner",
            repo="repo",
            run_id=1,
            environment_ids=[10],
            state=ReviewPendingDeploymentsRequestState.APPROVED,
            comment="example_value",
        )
        """
        _response = self._raw_client.review_pending_deployments(
            owner,
            repo,
            run_id,
            environment_ids=environment_ids,
            state=state,
            comment=comment,
            request_options=request_options,
        )
        return _response.data

    def rerun_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.rerun_workflow_run(
            owner="owner",
            repo="repo",
            run_id=1,
            enable_debug_logging=True,
        )
        """
        _response = self._raw_client.rerun_workflow_run(
            owner, repo, run_id, enable_debug_logging=enable_debug_logging, request_options=request_options
        )
        return _response.data

    def rerun_failed_jobs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.rerun_failed_jobs(
            owner="owner",
            repo="repo",
            run_id=1,
            enable_debug_logging=True,
        )
        """
        _response = self._raw_client.rerun_failed_jobs(
            owner, repo, run_id, enable_debug_logging=enable_debug_logging, request_options=request_options
        )
        return _response.data

    def get_workflow_run_usage(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkflowRunUsage:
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
        WorkflowRunUsage
            Successfully retrieved workflow run usage

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflow_runs.get_workflow_run_usage(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.get_workflow_run_usage(owner, repo, run_id, request_options=request_options)
        return _response.data


class AsyncWorkflowRunsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkflowRunsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkflowRunsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkflowRunsClient
        """
        return self._raw_client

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
    ) -> ListWorkflowRunsForRepoResponse:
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
        ListWorkflowRunsForRepoResponse
            Successfully retrieved workflow runs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.list_workflow_runs_for_repo(
                owner="owner",
                repo="repo",
                actor="example_value",
                branch="example_value",
                event="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workflow_runs_for_repo(
            owner,
            repo,
            actor=actor,
            branch=branch,
            event=event,
            status=status,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkflowRun:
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
        WorkflowRun
            Successfully retrieved workflow run

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.get_workflow_run(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

    async def delete_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.delete_workflow_run(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

    async def approve_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.approve_workflow_run(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.approve_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

    async def get_workflow_run_approvals(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EnvironmentApproval]:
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
        typing.List[EnvironmentApproval]
            Successfully retrieved approvals

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.get_workflow_run_approvals(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_run_approvals(
            owner, repo, run_id, request_options=request_options
        )
        return _response.data

    async def get_workflow_run_attempt(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowRun:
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
        WorkflowRun
            Successfully retrieved workflow run attempt

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.get_workflow_run_attempt(
                owner="owner",
                repo="repo",
                run_id=1,
                attempt_number=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_run_attempt(
            owner, repo, run_id, attempt_number, request_options=request_options
        )
        return _response.data

    async def download_workflow_run_attempt_logs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        attempt_number: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.download_workflow_run_attempt_logs(
                owner="owner",
                repo="repo",
                run_id=1,
                attempt_number=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_workflow_run_attempt_logs(
            owner, repo, run_id, attempt_number, request_options=request_options
        )
        return _response.data

    async def cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.cancel_workflow_run(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_workflow_run(owner, repo, run_id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern.workflow_runs import ReviewCustomGatesForRunRequestState

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.review_custom_gates_for_run(
                owner="owner",
                repo="repo",
                run_id=1,
                environment_name="example_value",
                state=ReviewCustomGatesForRunRequestState.APPROVED,
                comment="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.review_custom_gates_for_run(
            owner,
            repo,
            run_id,
            environment_name=environment_name,
            state=state,
            comment=comment,
            request_options=request_options,
        )
        return _response.data

    async def force_cancel_workflow_run(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.force_cancel_workflow_run(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.force_cancel_workflow_run(
            owner, repo, run_id, request_options=request_options
        )
        return _response.data

    async def download_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.download_workflow_run_logs(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_workflow_run_logs(
            owner, repo, run_id, request_options=request_options
        )
        return _response.data

    async def delete_workflow_run_logs(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.delete_workflow_run_logs(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflow_run_logs(
            owner, repo, run_id, request_options=request_options
        )
        return _response.data

    async def get_pending_deployments(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PendingDeployment]:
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
        typing.List[PendingDeployment]
            Successfully retrieved pending deployments

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.get_pending_deployments(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_pending_deployments(owner, repo, run_id, request_options=request_options)
        return _response.data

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
    ) -> typing.List[Deployment]:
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
        typing.List[Deployment]
            Successfully reviewed pending deployments

        Examples
        --------
        import asyncio

        from fern.workflow_runs import ReviewPendingDeploymentsRequestState

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.review_pending_deployments(
                owner="owner",
                repo="repo",
                run_id=1,
                environment_ids=[10],
                state=ReviewPendingDeploymentsRequestState.APPROVED,
                comment="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.review_pending_deployments(
            owner,
            repo,
            run_id,
            environment_ids=environment_ids,
            state=state,
            comment=comment,
            request_options=request_options,
        )
        return _response.data

    async def rerun_workflow_run(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.rerun_workflow_run(
                owner="owner",
                repo="repo",
                run_id=1,
                enable_debug_logging=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rerun_workflow_run(
            owner, repo, run_id, enable_debug_logging=enable_debug_logging, request_options=request_options
        )
        return _response.data

    async def rerun_failed_jobs(
        self,
        owner: str,
        repo: str,
        run_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.rerun_failed_jobs(
                owner="owner",
                repo="repo",
                run_id=1,
                enable_debug_logging=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rerun_failed_jobs(
            owner, repo, run_id, enable_debug_logging=enable_debug_logging, request_options=request_options
        )
        return _response.data

    async def get_workflow_run_usage(
        self, owner: str, repo: str, run_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WorkflowRunUsage:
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
        WorkflowRunUsage
            Successfully retrieved workflow run usage

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflow_runs.get_workflow_run_usage(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_run_usage(owner, repo, run_id, request_options=request_options)
        return _response.data
