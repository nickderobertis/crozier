

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.operation import Operation
from ..types.release_workflow_capabilities import ReleaseWorkflowCapabilities
from .raw_client import AsyncRawOperationsClient, RawOperationsClient


class OperationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOperationsClient
        """
        return self._raw_client

    def get_release_workflow_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseWorkflowCapabilities:
        """
        Returns token owner/scopes, supported features, upload schema compatibility, and non-secret configured resource choices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCapabilities
            Authenticated non-secret integration capability metadata.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.operations.get_release_workflow_capabilities()
        """
        _response = self._raw_client.get_release_workflow_capabilities(request_options=request_options)
        return _response.data

    def get_open_api(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns the generated OpenAPI 3.1 contract used by the instance-local interactive documentation.

        Parameters
        ----------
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
        client.operations.get_open_api()
        """
        _response = self._raw_client.get_open_api(request_options=request_options)
        return _response.data

    def get_workflow_operation(
        self, workflow_id: str, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Operation:
        """
        Returns durable status for one owner-scoped workflow operation.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        operation_id : str
            Durable workflow operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Current operation status.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.operations.get_workflow_operation(
            workflow_id="workflow-example",
            operation_id="operation-example",
        )
        """
        _response = self._raw_client.get_workflow_operation(workflow_id, operation_id, request_options=request_options)
        return _response.data

    def cancel_workflow_operation(
        self, workflow_id: str, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Operation:
        """
        Requests cancellation without workflow revision or idempotency authority.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        operation_id : str
            Durable workflow operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Operation status after cancellation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.operations.cancel_workflow_operation(
            workflow_id="workflow-example",
            operation_id="operation-example",
        )
        """
        _response = self._raw_client.cancel_workflow_operation(
            workflow_id, operation_id, request_options=request_options
        )
        return _response.data


class AsyncOperationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOperationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOperationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOperationsClient
        """
        return self._raw_client

    async def get_release_workflow_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReleaseWorkflowCapabilities:
        """
        Returns token owner/scopes, supported features, upload schema compatibility, and non-secret configured resource choices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReleaseWorkflowCapabilities
            Authenticated non-secret integration capability metadata.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.operations.get_release_workflow_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_release_workflow_capabilities(request_options=request_options)
        return _response.data

    async def get_open_api(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Returns the generated OpenAPI 3.1 contract used by the instance-local interactive documentation.

        Parameters
        ----------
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
            await client.operations.get_open_api()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_open_api(request_options=request_options)
        return _response.data

    async def get_workflow_operation(
        self, workflow_id: str, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Operation:
        """
        Returns durable status for one owner-scoped workflow operation.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        operation_id : str
            Durable workflow operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Current operation status.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.operations.get_workflow_operation(
                workflow_id="workflow-example",
                operation_id="operation-example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_workflow_operation(
            workflow_id, operation_id, request_options=request_options
        )
        return _response.data

    async def cancel_workflow_operation(
        self, workflow_id: str, operation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Operation:
        """
        Requests cancellation without workflow revision or idempotency authority.

        Parameters
        ----------
        workflow_id : str
            Owner-scoped workflow identifier.

        operation_id : str
            Durable workflow operation identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operation
            Operation status after cancellation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.operations.cancel_workflow_operation(
                workflow_id="workflow-example",
                operation_id="operation-example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_workflow_operation(
            workflow_id, operation_id, request_options=request_options
        )
        return _response.data
