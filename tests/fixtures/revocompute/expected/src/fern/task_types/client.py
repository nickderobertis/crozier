

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.task_catalog import TaskCatalog
from ..types.task_parameter_schema import TaskParameterSchema
from ..types.task_type_detail import TaskTypeDetail
from .raw_client import AsyncRawTaskTypesClient, RawTaskTypesClient


class TaskTypesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTaskTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTaskTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTaskTypesClient
        """
        return self._raw_client

    def list_task_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> TaskCatalog:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskCatalog
            Ordered scientific categories and enabled task summaries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.task_types.list_task_types()
        """
        _response = self._raw_client.list_task_types(request_options=request_options)
        return _response.data

    def get_task_type(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> TaskTypeDetail:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskTypeDetail
            One method's scientific, access, input, and workspace contract; parameters_url identifies the canonical parameter schema

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.task_types.get_task_type(
            name="gremlin",
        )
        """
        _response = self._raw_client.get_task_type(name, request_options=request_options)
        return _response.data

    def get_task_parameter_schema(
        self, task_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskParameterSchema:
        """
        Returns the Draft 2020-12 JSON Schema declared under parameters in the enabled TaskType's owning task.yaml. This route is anonymous and is the canonical machine-readable parameter reference.

        Parameters
        ----------
        task_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskParameterSchema
            Canonical task.yaml-owned parameter JSON Schema

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.task_types.get_task_parameter_schema(
            task_type="task_type",
        )
        """
        _response = self._raw_client.get_task_parameter_schema(task_type, request_options=request_options)
        return _response.data


class AsyncTaskTypesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTaskTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTaskTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTaskTypesClient
        """
        return self._raw_client

    async def list_task_types(self, *, request_options: typing.Optional[RequestOptions] = None) -> TaskCatalog:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskCatalog
            Ordered scientific categories and enabled task summaries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_types.list_task_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_task_types(request_options=request_options)
        return _response.data

    async def get_task_type(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskTypeDetail:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskTypeDetail
            One method's scientific, access, input, and workspace contract; parameters_url identifies the canonical parameter schema

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_types.get_task_type(
                name="gremlin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_type(name, request_options=request_options)
        return _response.data

    async def get_task_parameter_schema(
        self, task_type: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TaskParameterSchema:
        """
        Returns the Draft 2020-12 JSON Schema declared under parameters in the enabled TaskType's owning task.yaml. This route is anonymous and is the canonical machine-readable parameter reference.

        Parameters
        ----------
        task_type : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TaskParameterSchema
            Canonical task.yaml-owned parameter JSON Schema

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.task_types.get_task_parameter_schema(
                task_type="task_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_task_parameter_schema(task_type, request_options=request_options)
        return _response.data
