

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.saved_workflow import SavedWorkflow
from .raw_client import AsyncRawWorkflowManagementClient, RawWorkflowManagementClient
from .types.get_saved_response import GetSavedResponse


class WorkflowManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorkflowManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorkflowManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorkflowManagementClient
        """
        return self._raw_client

    def list_workflow_templates(self, *, request_options: typing.Optional[RequestOptions] = None) -> SavedWorkflow:
        """
        Get all available workflow templates that can be used as starting points for new workflows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedWorkflow
            List of workflow templates

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.workflow_management.list_workflow_templates()
        """
        _response = self._raw_client.list_workflow_templates(request_options=request_options)
        return _response.data

    def list_saved_workflows(
        self,
        *,
        project_id: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        global_: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSavedResponse:
        """
        Get workflows with flexible filtering by project, scope, or global visibility.

        Parameters
        ----------
        project_id : typing.Optional[str]
            Filter by project ID

        scope : typing.Optional[str]
            Filter by scope (project|global|cross-project)

        global_ : typing.Optional[str]
            Show only global workflows (true/false)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSavedResponse
            List of workflows

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.workflow_management.list_saved_workflows()
        """
        _response = self._raw_client.list_saved_workflows(
            project_id=project_id, scope=scope, global_=global_, request_options=request_options
        )
        return _response.data


class AsyncWorkflowManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorkflowManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorkflowManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorkflowManagementClient
        """
        return self._raw_client

    async def list_workflow_templates(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SavedWorkflow:
        """
        Get all available workflow templates that can be used as starting points for new workflows.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SavedWorkflow
            List of workflow templates

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.workflow_management.list_workflow_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_workflow_templates(request_options=request_options)
        return _response.data

    async def list_saved_workflows(
        self,
        *,
        project_id: typing.Optional[str] = None,
        scope: typing.Optional[str] = None,
        global_: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSavedResponse:
        """
        Get workflows with flexible filtering by project, scope, or global visibility.

        Parameters
        ----------
        project_id : typing.Optional[str]
            Filter by project ID

        scope : typing.Optional[str]
            Filter by scope (project|global|cross-project)

        global_ : typing.Optional[str]
            Show only global workflows (true/false)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSavedResponse
            List of workflows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.workflow_management.list_saved_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_saved_workflows(
            project_id=project_id, scope=scope, global_=global_, request_options=request_options
        )
        return _response.data
