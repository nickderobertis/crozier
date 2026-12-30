

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_all_workflows_response import GetAllWorkflowsResponse
from .raw_client import AsyncRawWorkflowsClient, RawWorkflowsClient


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

    def get_all_workflows(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAllWorkflowsResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllWorkflowsResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.workflows.get_all_workflows()
        """
        _response = self._raw_client.get_all_workflows(request_options=request_options)
        return _response.data

    def add_workflow(
        self,
        *,
        name: str,
        input: str,
        action: str,
        trigger: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : str

        input : str

        action : str

        trigger : typing.Optional[str]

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
        client.workflows.add_workflow(
            name="name",
            input="input",
            action="action",
        )
        """
        _response = self._raw_client.add_workflow(
            name=name, input=input, action=action, trigger=trigger, request_options=request_options
        )
        return _response.data

    def update_workflow(
        self,
        workflow: str,
        *,
        name: str,
        input: str,
        action: str,
        trigger: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        workflow : str
            ID of the workflow

        name : str

        input : str

        action : str

        trigger : typing.Optional[str]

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
        client.workflows.update_workflow(
            workflow="workflow",
            name="name",
            input="input",
            action="action",
        )
        """
        _response = self._raw_client.update_workflow(
            workflow, name=name, input=input, action=action, trigger=trigger, request_options=request_options
        )
        return _response.data

    def delete_workflow(self, workflow: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        workflow : str
            ID of the workflow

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
        client.workflows.delete_workflow(
            workflow="workflow",
        )
        """
        _response = self._raw_client.delete_workflow(workflow, request_options=request_options)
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

    async def get_all_workflows(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllWorkflowsResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllWorkflowsResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.workflows.get_all_workflows()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_workflows(request_options=request_options)
        return _response.data

    async def add_workflow(
        self,
        *,
        name: str,
        input: str,
        action: str,
        trigger: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """


        Parameters
        ----------
        name : str

        input : str

        action : str

        trigger : typing.Optional[str]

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
            await client.workflows.add_workflow(
                name="name",
                input="input",
                action="action",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_workflow(
            name=name, input=input, action=action, trigger=trigger, request_options=request_options
        )
        return _response.data

    async def update_workflow(
        self,
        workflow: str,
        *,
        name: str,
        input: str,
        action: str,
        trigger: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        workflow : str
            ID of the workflow

        name : str

        input : str

        action : str

        trigger : typing.Optional[str]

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
            await client.workflows.update_workflow(
                workflow="workflow",
                name="name",
                input="input",
                action="action",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_workflow(
            workflow, name=name, input=input, action=action, trigger=trigger, request_options=request_options
        )
        return _response.data

    async def delete_workflow(self, workflow: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        workflow : str
            ID of the workflow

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
            await client.workflows.delete_workflow(
                workflow="workflow",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_workflow(workflow, request_options=request_options)
        return _response.data
