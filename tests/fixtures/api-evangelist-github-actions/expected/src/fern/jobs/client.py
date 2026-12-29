

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job import Job
from .raw_client import AsyncRawJobsClient, RawJobsClient
from .types.list_jobs_for_workflow_run_attempt_response import ListJobsForWorkflowRunAttemptResponse
from .types.list_jobs_for_workflow_run_request_filter import ListJobsForWorkflowRunRequestFilter
from .types.list_jobs_for_workflow_run_response import ListJobsForWorkflowRunResponse


OMIT = typing.cast(typing.Any, ...)


class JobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawJobsClient
        """
        return self._raw_client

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
    ) -> ListJobsForWorkflowRunResponse:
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
        ListJobsForWorkflowRunResponse
            Successfully retrieved jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.list_jobs_for_workflow_run(
            owner="owner",
            repo="repo",
            run_id=1,
        )
        """
        _response = self._raw_client.list_jobs_for_workflow_run(
            owner, repo, run_id, filter=filter, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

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
    ) -> ListJobsForWorkflowRunAttemptResponse:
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
        ListJobsForWorkflowRunAttemptResponse
            Successfully retrieved jobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.list_jobs_for_workflow_run_attempt(
            owner="owner",
            repo="repo",
            run_id=1,
            attempt_number=1,
        )
        """
        _response = self._raw_client.list_jobs_for_workflow_run_attempt(
            owner, repo, run_id, attempt_number, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def get_job_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Job:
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
        Job
            Successfully retrieved job

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.get_job_for_workflow_run(
            owner="owner",
            repo="repo",
            job_id=1,
        )
        """
        _response = self._raw_client.get_job_for_workflow_run(owner, repo, job_id, request_options=request_options)
        return _response.data

    def download_job_logs_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.download_job_logs_for_workflow_run(
            owner="owner",
            repo="repo",
            job_id=1,
        )
        """
        _response = self._raw_client.download_job_logs_for_workflow_run(
            owner, repo, job_id, request_options=request_options
        )
        return _response.data

    def rerun_job_for_workflow_run(
        self,
        owner: str,
        repo: str,
        job_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.jobs.rerun_job_for_workflow_run(
            owner="owner",
            repo="repo",
            job_id=1,
            enable_debug_logging=True,
        )
        """
        _response = self._raw_client.rerun_job_for_workflow_run(
            owner, repo, job_id, enable_debug_logging=enable_debug_logging, request_options=request_options
        )
        return _response.data


class AsyncJobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawJobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawJobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawJobsClient
        """
        return self._raw_client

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
    ) -> ListJobsForWorkflowRunResponse:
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
        ListJobsForWorkflowRunResponse
            Successfully retrieved jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.list_jobs_for_workflow_run(
                owner="owner",
                repo="repo",
                run_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_jobs_for_workflow_run(
            owner, repo, run_id, filter=filter, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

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
    ) -> ListJobsForWorkflowRunAttemptResponse:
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
        ListJobsForWorkflowRunAttemptResponse
            Successfully retrieved jobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.list_jobs_for_workflow_run_attempt(
                owner="owner",
                repo="repo",
                run_id=1,
                attempt_number=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_jobs_for_workflow_run_attempt(
            owner, repo, run_id, attempt_number, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def get_job_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Job:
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
        Job
            Successfully retrieved job

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.get_job_for_workflow_run(
                owner="owner",
                repo="repo",
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_job_for_workflow_run(
            owner, repo, job_id, request_options=request_options
        )
        return _response.data

    async def download_job_logs_for_workflow_run(
        self, owner: str, repo: str, job_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.download_job_logs_for_workflow_run(
                owner="owner",
                repo="repo",
                job_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_job_logs_for_workflow_run(
            owner, repo, job_id, request_options=request_options
        )
        return _response.data

    async def rerun_job_for_workflow_run(
        self,
        owner: str,
        repo: str,
        job_id: int,
        *,
        enable_debug_logging: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.jobs.rerun_job_for_workflow_run(
                owner="owner",
                repo="repo",
                job_id=1,
                enable_debug_logging=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rerun_job_for_workflow_run(
            owner, repo, job_id, enable_debug_logging=enable_debug_logging, request_options=request_options
        )
        return _response.data
