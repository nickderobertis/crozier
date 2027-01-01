

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawEntitiesClient, RawEntitiesClient
from .types.entities_delete_request_entity_type import EntitiesDeleteRequestEntityType
from .types.entities_delete_response import EntitiesDeleteResponse
from .types.entities_list_response_item import EntitiesListResponseItem
from .types.entities_read_request_entity_type import EntitiesReadRequestEntityType


class EntitiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEntitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEntitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEntitiesClient
        """
        return self._raw_client

    def list(
        self,
        *,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[EntitiesListResponseItem]:
        """
        Parameters
        ----------
        org_id : typing.Optional[str]
            Filter entities by organization ID.

        project_id : typing.Optional[str]
            Filter entities by project ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EntitiesListResponseItem]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.entities.list()
        """
        _response = self._raw_client.list(org_id=org_id, project_id=project_id, request_options=request_options)
        return _response.data

    def filters_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            api_key="YOUR_API_KEY",
        )
        client.entities.filters_list()
        """
        _response = self._raw_client.filters_list(request_options=request_options)
        return _response.data

    def read(
        self,
        entity_type: EntitiesReadRequestEntityType,
        entity_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        entity_type : EntitiesReadRequestEntityType
            The type of the entity (user, agent, app, or run)

        entity_id : str
            The unique identifier of the entity

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.entities import EntitiesReadRequestEntityType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.entities.read(
            entity_type=EntitiesReadRequestEntityType.USER,
            entity_id="entity_id",
        )
        """
        _response = self._raw_client.read(entity_type, entity_id, request_options=request_options)
        return _response.data

    def delete(
        self,
        entity_type: EntitiesDeleteRequestEntityType,
        entity_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EntitiesDeleteResponse:
        """
        Parameters
        ----------
        entity_type : EntitiesDeleteRequestEntityType
            The type of the entity (user, agent, app, or run)

        entity_id : str
            The unique identifier of the entity

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EntitiesDeleteResponse
            Entity deleted successfully!

        Examples
        --------
        from fern.entities import EntitiesDeleteRequestEntityType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.entities.delete(
            entity_type=EntitiesDeleteRequestEntityType.USER,
            entity_id="entity_id",
        )
        """
        _response = self._raw_client.delete(entity_type, entity_id, request_options=request_options)
        return _response.data


class AsyncEntitiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEntitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEntitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEntitiesClient
        """
        return self._raw_client

    async def list(
        self,
        *,
        org_id: typing.Optional[str] = None,
        project_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[EntitiesListResponseItem]:
        """
        Parameters
        ----------
        org_id : typing.Optional[str]
            Filter entities by organization ID.

        project_id : typing.Optional[str]
            Filter entities by project ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EntitiesListResponseItem]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.entities.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(org_id=org_id, project_id=project_id, request_options=request_options)
        return _response.data

    async def filters_list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.entities.filters_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.filters_list(request_options=request_options)
        return _response.data

    async def read(
        self,
        entity_type: EntitiesReadRequestEntityType,
        entity_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        entity_type : EntitiesReadRequestEntityType
            The type of the entity (user, agent, app, or run)

        entity_id : str
            The unique identifier of the entity

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.entities import EntitiesReadRequestEntityType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.entities.read(
                entity_type=EntitiesReadRequestEntityType.USER,
                entity_id="entity_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read(entity_type, entity_id, request_options=request_options)
        return _response.data

    async def delete(
        self,
        entity_type: EntitiesDeleteRequestEntityType,
        entity_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EntitiesDeleteResponse:
        """
        Parameters
        ----------
        entity_type : EntitiesDeleteRequestEntityType
            The type of the entity (user, agent, app, or run)

        entity_id : str
            The unique identifier of the entity

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EntitiesDeleteResponse
            Entity deleted successfully!

        Examples
        --------
        import asyncio

        from fern.entities import EntitiesDeleteRequestEntityType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.entities.delete(
                entity_type=EntitiesDeleteRequestEntityType.USER,
                entity_id="entity_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(entity_type, entity_id, request_options=request_options)
        return _response.data
