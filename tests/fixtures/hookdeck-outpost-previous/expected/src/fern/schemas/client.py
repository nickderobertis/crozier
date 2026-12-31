

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.destination_type_schema import DestinationTypeSchema
from .raw_client import AsyncRawSchemasClient, RawSchemasClient
from .types.get_destination_type_schema_request_type import GetDestinationTypeSchemaRequestType


class SchemasClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSchemasClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSchemasClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSchemasClient
        """
        return self._raw_client

    def list_destination_type_schemas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DestinationTypeSchema]:
        """
        Returns a list of JSON-based input schemas for each available destination type.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DestinationTypeSchema]
            A list of destination type schemas.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.schemas.list_destination_type_schemas()
        """
        _response = self._raw_client.list_destination_type_schemas(request_options=request_options)
        return _response.data

    def get_destination_type_schema(
        self, type: GetDestinationTypeSchemaRequestType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DestinationTypeSchema:
        """
        Returns the input schema for a specific destination type.

        Parameters
        ----------
        type : GetDestinationTypeSchemaRequestType
            The type of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DestinationTypeSchema
            The schema for the specified destination type.

        Examples
        --------
        from fern.schemas import GetDestinationTypeSchemaRequestType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.schemas.get_destination_type_schema(
            type=GetDestinationTypeSchemaRequestType.WEBHOOK,
        )
        """
        _response = self._raw_client.get_destination_type_schema(type, request_options=request_options)
        return _response.data


class AsyncSchemasClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSchemasClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSchemasClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSchemasClient
        """
        return self._raw_client

    async def list_destination_type_schemas(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DestinationTypeSchema]:
        """
        Returns a list of JSON-based input schemas for each available destination type.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DestinationTypeSchema]
            A list of destination type schemas.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.schemas.list_destination_type_schemas()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_destination_type_schemas(request_options=request_options)
        return _response.data

    async def get_destination_type_schema(
        self, type: GetDestinationTypeSchemaRequestType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DestinationTypeSchema:
        """
        Returns the input schema for a specific destination type.

        Parameters
        ----------
        type : GetDestinationTypeSchemaRequestType
            The type of the destination.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DestinationTypeSchema
            The schema for the specified destination type.

        Examples
        --------
        import asyncio

        from fern.schemas import GetDestinationTypeSchemaRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.schemas.get_destination_type_schema(
                type=GetDestinationTypeSchemaRequestType.WEBHOOK,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_destination_type_schema(type, request_options=request_options)
        return _response.data
