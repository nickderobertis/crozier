

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.workflow import Workflow
from ..types.workflow_usage import WorkflowUsage
from .raw_client import AsyncRawWorkflowsClient, RawWorkflowsClient
from .types.create_workflow_dispatch_request_workflow_id import CreateWorkflowDispatchRequestWorkflowId
from .types.disable_workflow_request_workflow_id import DisableWorkflowRequestWorkflowId
from .types.enable_workflow_request_workflow_id import EnableWorkflowRequestWorkflowId
from .types.get_workflow_request_workflow_id import GetWorkflowRequestWorkflowId
from .types.get_workflow_usage_request_workflow_id import GetWorkflowUsageRequestWorkflowId
from .types.list_repo_workflows_response import ListRepoWorkflowsResponse
from .types.list_workflow_runs_request_status import ListWorkflowRunsRequestStatus
from .types.list_workflow_runs_request_workflow_id import ListWorkflowRunsRequestWorkflowId
from .types.list_workflow_runs_response import ListWorkflowRunsResponse


OMIT = typing.cast(typing.Any, ...)


class WorkflowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkflowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkflowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkflowsClient
        """
        return self._raw_client

    def list_repo_workflows(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoWorkflowsResponse:
        """
        Lists the workflows in a repository. Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoWorkflowsResponse
            Successfully retrieved workflows

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflows.list_repo_workflows(
            owner="owner",
            repo="repo",
        )
        """
        _response = self._raw_client.list_repo_workflows(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    def get_workflow(
        self,
        owner: str,
        repo: str,
        workflow_id: GetWorkflowRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
        """
        Gets a specific workflow. You can replace workflow_id with the workflow file name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : GetWorkflowRequestWorkflowId
            The ID of the workflow or the workflow file name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workflow
            Successfully retrieved workflow

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflows.get_workflow(
            owner="owner",
            repo="repo",
            workflow_id=1,
        )
        """
        _response = self._raw_client.get_workflow(owner, repo, workflow_id, request_options=request_options)
        return _response.data

    def disable_workflow(
        self,
        owner: str,
        repo: str,
        workflow_id: DisableWorkflowRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Disables a workflow and sets the state of the workflow to disabled_manually.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : DisableWorkflowRequestWorkflowId
            The ID of the workflow or the workflow file name.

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
        client.workflows.disable_workflow(
            owner="owner",
            repo="repo",
            workflow_id=1,
        )
        """
        _response = self._raw_client.disable_workflow(owner, repo, workflow_id, request_options=request_options)
        return _response.data

    def enable_workflow(
        self,
        owner: str,
        repo: str,
        workflow_id: EnableWorkflowRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Enables a workflow and sets the state of the workflow to active.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : EnableWorkflowRequestWorkflowId
            The ID of the workflow or the workflow file name.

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
        client.workflows.enable_workflow(
            owner="owner",
            repo="repo",
            workflow_id=1,
        )
        """
        _response = self._raw_client.enable_workflow(owner, repo, workflow_id, request_options=request_options)
        return _response.data

    def create_workflow_dispatch(
        self,
        owner: str,
        repo: str,
        workflow_id: CreateWorkflowDispatchRequestWorkflowId,
        *,
        ref: str,
        inputs: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Manually triggers a GitHub Actions workflow run. The workflow must be configured to support the workflow_dispatch event.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : CreateWorkflowDispatchRequestWorkflowId
            The ID of the workflow or the workflow file name.

        ref : str
            The git reference for the workflow. The reference can be a branch or tag name.

        inputs : typing.Optional[typing.Dict[str, str]]
            Input keys and values configured in the workflow file. The maximum number of properties is 10.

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
        client.workflows.create_workflow_dispatch(
            owner="owner",
            repo="repo",
            workflow_id=1,
            ref="example_value",
            inputs={"key": "value"},
        )
        """
        _response = self._raw_client.create_workflow_dispatch(
            owner, repo, workflow_id, ref=ref, inputs=inputs, request_options=request_options
        )
        return _response.data

    def list_workflow_runs(
        self,
        owner: str,
        repo: str,
        workflow_id: ListWorkflowRunsRequestWorkflowId,
        *,
        actor: typing.Optional[str] = None,
        branch: typing.Optional[str] = None,
        event: typing.Optional[str] = None,
        status: typing.Optional[ListWorkflowRunsRequestStatus] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListWorkflowRunsResponse:
        """
        List all workflow runs for a workflow. You can replace workflow_id with the workflow file name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : ListWorkflowRunsRequestWorkflowId
            The ID of the workflow or the workflow file name.

        actor : typing.Optional[str]

        branch : typing.Optional[str]

        event : typing.Optional[str]

        status : typing.Optional[ListWorkflowRunsRequestStatus]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWorkflowRunsResponse
            Successfully retrieved workflow runs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflows.list_workflow_runs(
            owner="owner",
            repo="repo",
            workflow_id=1,
            actor="example_value",
            branch="example_value",
            event="example_value",
        )
        """
        _response = self._raw_client.list_workflow_runs(
            owner,
            repo,
            workflow_id,
            actor=actor,
            branch=branch,
            event=event,
            status=status,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data

    def get_workflow_usage(
        self,
        owner: str,
        repo: str,
        workflow_id: GetWorkflowUsageRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowUsage:
        """
        Gets the number of billable minutes used by a specific workflow during the current billing cycle.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : GetWorkflowUsageRequestWorkflowId
            The ID of the workflow or the workflow file name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowUsage
            Successfully retrieved workflow usage

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflows.get_workflow_usage(
            owner="owner",
            repo="repo",
            workflow_id=1,
        )
        """
        _response = self._raw_client.get_workflow_usage(owner, repo, workflow_id, request_options=request_options)
        return _response.data


class AsyncWorkflowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkflowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkflowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkflowsClient
        """
        return self._raw_client

    async def list_repo_workflows(
        self,
        owner: str,
        repo: str,
        *,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListRepoWorkflowsResponse:
        """
        Lists the workflows in a repository. Anyone with read access to the repository can use this endpoint.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListRepoWorkflowsResponse
            Successfully retrieved workflows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.list_repo_workflows(
                owner="owner",
                repo="repo",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_repo_workflows(
            owner, repo, per_page=per_page, page=page, request_options=request_options
        )
        return _response.data

    async def get_workflow(
        self,
        owner: str,
        repo: str,
        workflow_id: GetWorkflowRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Workflow:
        """
        Gets a specific workflow. You can replace workflow_id with the workflow file name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : GetWorkflowRequestWorkflowId
            The ID of the workflow or the workflow file name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Workflow
            Successfully retrieved workflow

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.get_workflow(
                owner="owner",
                repo="repo",
                workflow_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow(owner, repo, workflow_id, request_options=request_options)
        return _response.data

    async def disable_workflow(
        self,
        owner: str,
        repo: str,
        workflow_id: DisableWorkflowRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Disables a workflow and sets the state of the workflow to disabled_manually.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : DisableWorkflowRequestWorkflowId
            The ID of the workflow or the workflow file name.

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
            await client.workflows.disable_workflow(
                owner="owner",
                repo="repo",
                workflow_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_workflow(owner, repo, workflow_id, request_options=request_options)
        return _response.data

    async def enable_workflow(
        self,
        owner: str,
        repo: str,
        workflow_id: EnableWorkflowRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Enables a workflow and sets the state of the workflow to active.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : EnableWorkflowRequestWorkflowId
            The ID of the workflow or the workflow file name.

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
            await client.workflows.enable_workflow(
                owner="owner",
                repo="repo",
                workflow_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.enable_workflow(owner, repo, workflow_id, request_options=request_options)
        return _response.data

    async def create_workflow_dispatch(
        self,
        owner: str,
        repo: str,
        workflow_id: CreateWorkflowDispatchRequestWorkflowId,
        *,
        ref: str,
        inputs: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Manually triggers a GitHub Actions workflow run. The workflow must be configured to support the workflow_dispatch event.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : CreateWorkflowDispatchRequestWorkflowId
            The ID of the workflow or the workflow file name.

        ref : str
            The git reference for the workflow. The reference can be a branch or tag name.

        inputs : typing.Optional[typing.Dict[str, str]]
            Input keys and values configured in the workflow file. The maximum number of properties is 10.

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
            await client.workflows.create_workflow_dispatch(
                owner="owner",
                repo="repo",
                workflow_id=1,
                ref="example_value",
                inputs={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_workflow_dispatch(
            owner, repo, workflow_id, ref=ref, inputs=inputs, request_options=request_options
        )
        return _response.data

    async def list_workflow_runs(
        self,
        owner: str,
        repo: str,
        workflow_id: ListWorkflowRunsRequestWorkflowId,
        *,
        actor: typing.Optional[str] = None,
        branch: typing.Optional[str] = None,
        event: typing.Optional[str] = None,
        status: typing.Optional[ListWorkflowRunsRequestStatus] = None,
        per_page: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListWorkflowRunsResponse:
        """
        List all workflow runs for a workflow. You can replace workflow_id with the workflow file name.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : ListWorkflowRunsRequestWorkflowId
            The ID of the workflow or the workflow file name.

        actor : typing.Optional[str]

        branch : typing.Optional[str]

        event : typing.Optional[str]

        status : typing.Optional[ListWorkflowRunsRequestStatus]

        per_page : typing.Optional[int]
            The number of results per page (max 100).

        page : typing.Optional[int]
            The page number of the results to fetch.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWorkflowRunsResponse
            Successfully retrieved workflow runs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.list_workflow_runs(
                owner="owner",
                repo="repo",
                workflow_id=1,
                actor="example_value",
                branch="example_value",
                event="example_value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workflow_runs(
            owner,
            repo,
            workflow_id,
            actor=actor,
            branch=branch,
            event=event,
            status=status,
            per_page=per_page,
            page=page,
            request_options=request_options,
        )
        return _response.data

    async def get_workflow_usage(
        self,
        owner: str,
        repo: str,
        workflow_id: GetWorkflowUsageRequestWorkflowId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WorkflowUsage:
        """
        Gets the number of billable minutes used by a specific workflow during the current billing cycle.

        Parameters
        ----------
        owner : str
            The account owner of the repository.

        repo : str
            The name of the repository without the .git extension.

        workflow_id : GetWorkflowUsageRequestWorkflowId
            The ID of the workflow or the workflow file name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkflowUsage
            Successfully retrieved workflow usage

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.get_workflow_usage(
                owner="owner",
                repo="repo",
                workflow_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_usage(owner, repo, workflow_id, request_options=request_options)
        return _response.data
