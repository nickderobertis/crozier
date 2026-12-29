

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWorkflowExecutionClient, RawWorkflowExecutionClient
from .types.post_api_invoke_request_workflow import PostApiInvokeRequestWorkflow
from .types.post_api_invoke_response import PostApiInvokeResponse


OMIT = typing.cast(typing.Any, ...)


class WorkflowExecutionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkflowExecutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkflowExecutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkflowExecutionClient
        """
        return self._raw_client

    def execute_workflow_with_multi_agent_orchestration(
        self,
        *,
        workflow: PostApiInvokeRequestWorkflow,
        thread_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiInvokeResponse:
        """
        Execute single-agent or multi-agent workflows with dependencies, parallel execution, and real-time monitoring.

        Parameters
        ----------
        workflow : PostApiInvokeRequestWorkflow

        thread_id : typing.Optional[str]
            Resume existing workflow

        project_id : typing.Optional[str]
            Project context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiInvokeResponse
            Workflow execution result

        Examples
        --------
        from fern import FernApi, WorkflowStep

        client = FernApi()
        client.workflow_execution.execute_workflow_with_multi_agent_orchestration(
            workflow=WorkflowStep(),
        )
        """
        _response = self._raw_client.execute_workflow_with_multi_agent_orchestration(
            workflow=workflow, thread_id=thread_id, project_id=project_id, request_options=request_options
        )
        return _response.data


class AsyncWorkflowExecutionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkflowExecutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkflowExecutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkflowExecutionClient
        """
        return self._raw_client

    async def execute_workflow_with_multi_agent_orchestration(
        self,
        *,
        workflow: PostApiInvokeRequestWorkflow,
        thread_id: typing.Optional[str] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiInvokeResponse:
        """
        Execute single-agent or multi-agent workflows with dependencies, parallel execution, and real-time monitoring.

        Parameters
        ----------
        workflow : PostApiInvokeRequestWorkflow

        thread_id : typing.Optional[str]
            Resume existing workflow

        project_id : typing.Optional[str]
            Project context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiInvokeResponse
            Workflow execution result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, WorkflowStep

        client = AsyncFernApi()


        async def main() -> None:
            await client.workflow_execution.execute_workflow_with_multi_agent_orchestration(
                workflow=WorkflowStep(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.execute_workflow_with_multi_agent_orchestration(
            workflow=workflow, thread_id=thread_id, project_id=project_id, request_options=request_options
        )
        return _response.data
