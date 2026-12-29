

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.configurable_data_sink_names import ConfigurableDataSinkNames
from ..types.data_sink import DataSink
from ..types.data_sink_create_component import DataSinkCreateComponent
from .raw_client import AsyncRawDataSinksClient, RawDataSinksClient
from .types.data_sink_update_component import DataSinkUpdateComponent


OMIT = typing.cast(typing.Any, ...)


class DataSinksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDataSinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDataSinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDataSinksClient
        """
        return self._raw_client

    def list_data_sinks(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DataSink]:
        """
        List data sinks for a given project.

        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DataSink]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.data_sinks.list_data_sinks()
        """
        _response = self._raw_client.list_data_sinks(
            project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def create_data_sink(
        self,
        *,
        name: str,
        sink_type: ConfigurableDataSinkNames,
        component: DataSinkCreateComponent,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSink:
        """
        Create a new data sink.

        Parameters
        ----------
        name : str
            The name of the data sink.

        sink_type : ConfigurableDataSinkNames

        component : DataSinkCreateComponent
            Component that implements the data sink

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSink
            Successful Response

        Examples
        --------
        from fern import ConfigurableDataSinkNames, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.data_sinks.create_data_sink(
            name="name",
            sink_type=ConfigurableDataSinkNames.PINECONE,
            component={"key": "value"},
        )
        """
        _response = self._raw_client.create_data_sink(
            name=name,
            sink_type=sink_type,
            component=component,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    def get_data_sink(self, data_sink_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DataSink:
        """
        Get a data sink by ID.

        Parameters
        ----------
        data_sink_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSink
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.data_sinks.get_data_sink(
            data_sink_id="data_sink_id",
        )
        """
        _response = self._raw_client.get_data_sink(data_sink_id, request_options=request_options)
        return _response.data

    def update_data_sink(
        self,
        data_sink_id: str,
        *,
        sink_type: ConfigurableDataSinkNames,
        name: typing.Optional[str] = OMIT,
        component: typing.Optional[DataSinkUpdateComponent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSink:
        """
        Update a data sink by ID.

        Parameters
        ----------
        data_sink_id : str

        sink_type : ConfigurableDataSinkNames

        name : typing.Optional[str]
            The name of the data sink.

        component : typing.Optional[DataSinkUpdateComponent]
            Component that implements the data sink

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSink
            Successful Response

        Examples
        --------
        from fern import ConfigurableDataSinkNames, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.data_sinks.update_data_sink(
            data_sink_id="data_sink_id",
            sink_type=ConfigurableDataSinkNames.PINECONE,
        )
        """
        _response = self._raw_client.update_data_sink(
            data_sink_id, sink_type=sink_type, name=name, component=component, request_options=request_options
        )
        return _response.data

    def delete_data_sink(self, data_sink_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a data sink by ID.

        Parameters
        ----------
        data_sink_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.data_sinks.delete_data_sink(
            data_sink_id="data_sink_id",
        )
        """
        _response = self._raw_client.delete_data_sink(data_sink_id, request_options=request_options)
        return _response.data


class AsyncDataSinksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDataSinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDataSinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDataSinksClient
        """
        return self._raw_client

    async def list_data_sinks(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[DataSink]:
        """
        List data sinks for a given project.

        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DataSink]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.data_sinks.list_data_sinks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_data_sinks(
            project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def create_data_sink(
        self,
        *,
        name: str,
        sink_type: ConfigurableDataSinkNames,
        component: DataSinkCreateComponent,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSink:
        """
        Create a new data sink.

        Parameters
        ----------
        name : str
            The name of the data sink.

        sink_type : ConfigurableDataSinkNames

        component : DataSinkCreateComponent
            Component that implements the data sink

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSink
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ConfigurableDataSinkNames

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.data_sinks.create_data_sink(
                name="name",
                sink_type=ConfigurableDataSinkNames.PINECONE,
                component={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_data_sink(
            name=name,
            sink_type=sink_type,
            component=component,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    async def get_data_sink(
        self, data_sink_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DataSink:
        """
        Get a data sink by ID.

        Parameters
        ----------
        data_sink_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSink
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.data_sinks.get_data_sink(
                data_sink_id="data_sink_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_data_sink(data_sink_id, request_options=request_options)
        return _response.data

    async def update_data_sink(
        self,
        data_sink_id: str,
        *,
        sink_type: ConfigurableDataSinkNames,
        name: typing.Optional[str] = OMIT,
        component: typing.Optional[DataSinkUpdateComponent] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DataSink:
        """
        Update a data sink by ID.

        Parameters
        ----------
        data_sink_id : str

        sink_type : ConfigurableDataSinkNames

        name : typing.Optional[str]
            The name of the data sink.

        component : typing.Optional[DataSinkUpdateComponent]
            Component that implements the data sink

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataSink
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ConfigurableDataSinkNames

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.data_sinks.update_data_sink(
                data_sink_id="data_sink_id",
                sink_type=ConfigurableDataSinkNames.PINECONE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_data_sink(
            data_sink_id, sink_type=sink_type, name=name, component=component, request_options=request_options
        )
        return _response.data

    async def delete_data_sink(
        self, data_sink_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a data sink by ID.

        Parameters
        ----------
        data_sink_id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.data_sinks.delete_data_sink(
                data_sink_id="data_sink_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_data_sink(data_sink_id, request_options=request_options)
        return _response.data
