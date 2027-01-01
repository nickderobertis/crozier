

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.diff import Diff
from ..types.schema import Schema
from .raw_client import AsyncRawSchemaClient, RawSchemaClient
from .types.schema_diff_response import SchemaDiffResponse
from .types.schema_snapshot_request_export import SchemaSnapshotRequestExport


OMIT = typing.cast(typing.Any, ...)


class SchemaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSchemaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSchemaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSchemaClient
        """
        return self._raw_client

    def snapshot(
        self,
        *,
        export: typing.Optional[SchemaSnapshotRequestExport] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Retrieve the current schema. This endpoint is only available to admin users.

        Parameters
        ----------
        export : typing.Optional[SchemaSnapshotRequestExport]
            Saves the API response to a file. Accepts one of "csv", "csv_utf8", "json", "xml", "yaml".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.schema.snapshot()
        """
        with self._raw_client.snapshot(export=export, request_options=request_options) as r:
            yield from r.data

    def apply(
        self, *, data: typing.Optional[Diff] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Update the instance's schema by passing the diff previously retrieved via `/schema/diff` endpoint in the JSON request body or a JSON/YAML file. This endpoint is only available to admin users.

        Parameters
        ----------
        data : typing.Optional[Diff]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.schema.apply()
        """
        _response = self._raw_client.apply(data=data, request_options=request_options)
        return _response.data

    def diff(
        self,
        *,
        force: typing.Optional[bool] = None,
        data: typing.Optional[Schema] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[SchemaDiffResponse]:
        """
        Compare the current instance's schema against the schema snapshot in JSON request body or a JSON/YAML file and retrieve the difference. This endpoint is only available to admin users.

        Parameters
        ----------
        force : typing.Optional[bool]
            Bypass version and database vendor restrictions.

        data : typing.Optional[Schema]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SchemaDiffResponse]
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.schema.diff()
        """
        _response = self._raw_client.diff(force=force, data=data, request_options=request_options)
        return _response.data


class AsyncSchemaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSchemaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSchemaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSchemaClient
        """
        return self._raw_client

    async def snapshot(
        self,
        *,
        export: typing.Optional[SchemaSnapshotRequestExport] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Retrieve the current schema. This endpoint is only available to admin users.

        Parameters
        ----------
        export : typing.Optional[SchemaSnapshotRequestExport]
            Saves the API response to a file. Accepts one of "csv", "csv_utf8", "json", "xml", "yaml".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.schema.snapshot()


        asyncio.run(main())
        """
        async with self._raw_client.snapshot(export=export, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def apply(
        self, *, data: typing.Optional[Diff] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Update the instance's schema by passing the diff previously retrieved via `/schema/diff` endpoint in the JSON request body or a JSON/YAML file. This endpoint is only available to admin users.

        Parameters
        ----------
        data : typing.Optional[Diff]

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.schema.apply()


        asyncio.run(main())
        """
        _response = await self._raw_client.apply(data=data, request_options=request_options)
        return _response.data

    async def diff(
        self,
        *,
        force: typing.Optional[bool] = None,
        data: typing.Optional[Schema] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[SchemaDiffResponse]:
        """
        Compare the current instance's schema against the schema snapshot in JSON request body or a JSON/YAML file and retrieve the difference. This endpoint is only available to admin users.

        Parameters
        ----------
        force : typing.Optional[bool]
            Bypass version and database vendor restrictions.

        data : typing.Optional[Schema]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SchemaDiffResponse]
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.schema.diff()


        asyncio.run(main())
        """
        _response = await self._raw_client.diff(force=force, data=data, request_options=request_options)
        return _response.data
