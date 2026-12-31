

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.legal_entity import LegalEntity
from .raw_client import AsyncRawCoreLegalEntitiesClient, RawCoreLegalEntitiesClient


class CoreLegalEntitiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreLegalEntitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreLegalEntitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreLegalEntitiesClient
        """
        return self._raw_client

    def get_a_collection_of_legal_entities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LegalEntity]:
        """
        Get a collection of Legal Entities

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LegalEntity]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_legal_entities.get_a_collection_of_legal_entities()
        """
        _response = self._raw_client.get_a_collection_of_legal_entities(request_options=request_options)
        return _response.data

    def get_a_legal_entity_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegalEntity:
        """
        Get a Legal Entity by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegalEntity
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_legal_entities.get_a_legal_entity_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_legal_entity_by_id(id, request_options=request_options)
        return _response.data


class AsyncCoreLegalEntitiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreLegalEntitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreLegalEntitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreLegalEntitiesClient
        """
        return self._raw_client

    async def get_a_collection_of_legal_entities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[LegalEntity]:
        """
        Get a collection of Legal Entities

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LegalEntity]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_legal_entities.get_a_collection_of_legal_entities()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_collection_of_legal_entities(request_options=request_options)
        return _response.data

    async def get_a_legal_entity_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LegalEntity:
        """
        Get a Legal Entity by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LegalEntity
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_legal_entities.get_a_legal_entity_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_legal_entity_by_id(id, request_options=request_options)
        return _response.data
