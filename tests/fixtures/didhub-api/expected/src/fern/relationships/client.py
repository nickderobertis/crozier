

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_relationship_response import PaginatedRelationshipResponse
from ..types.relationship import Relationship
from .raw_client import AsyncRawRelationshipsClient, RawRelationshipsClient


OMIT = typing.cast(typing.Any, ...)


class RelationshipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRelationshipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRelationshipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRelationshipsClient
        """
        return self._raw_client

    def list_relationships(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        alter_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedRelationshipResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        alter_id : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedRelationshipResponse
            Relationships

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.relationships.list_relationships()
        """
        _response = self._raw_client.list_relationships(
            page=page, per_page=per_page, alter_id=alter_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    def create_relationship(
        self,
        *,
        relation_type: str,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Relationship:
        """
        Parameters
        ----------
        relation_type : str
            Type of relationship

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Relationship
            Created relationship

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.relationships.create_relationship(
            relation_type="relationType",
        )
        """
        _response = self._raw_client.create_relationship(
            relation_type=relation_type,
            side_a_user_id=side_a_user_id,
            side_a_alter_id=side_a_alter_id,
            side_b_user_id=side_b_user_id,
            side_b_alter_id=side_b_alter_id,
            past_life=past_life,
            request_options=request_options,
        )
        return _response.data

    def delete_relationship(
        self, relationship_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        relationship_id : str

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
        client.relationships.delete_relationship(
            relationship_id="relationshipId",
        )
        """
        _response = self._raw_client.delete_relationship(relationship_id, request_options=request_options)
        return _response.data

    def update_relationship(
        self,
        relationship_id: str,
        *,
        relation_type: typing.Optional[str] = OMIT,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Relationship:
        """
        Parameters
        ----------
        relationship_id : str

        relation_type : typing.Optional[str]

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Relationship
            Updated relationship

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.relationships.update_relationship(
            relationship_id="relationshipId",
        )
        """
        _response = self._raw_client.update_relationship(
            relationship_id,
            relation_type=relation_type,
            side_a_user_id=side_a_user_id,
            side_a_alter_id=side_a_alter_id,
            side_b_user_id=side_b_user_id,
            side_b_alter_id=side_b_alter_id,
            past_life=past_life,
            request_options=request_options,
        )
        return _response.data


class AsyncRelationshipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRelationshipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRelationshipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRelationshipsClient
        """
        return self._raw_client

    async def list_relationships(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        alter_id: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedRelationshipResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        alter_id : typing.Optional[str]

        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedRelationshipResponse
            Relationships

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.relationships.list_relationships()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_relationships(
            page=page, per_page=per_page, alter_id=alter_id, user_id=user_id, request_options=request_options
        )
        return _response.data

    async def create_relationship(
        self,
        *,
        relation_type: str,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Relationship:
        """
        Parameters
        ----------
        relation_type : str
            Type of relationship

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Relationship
            Created relationship

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.relationships.create_relationship(
                relation_type="relationType",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_relationship(
            relation_type=relation_type,
            side_a_user_id=side_a_user_id,
            side_a_alter_id=side_a_alter_id,
            side_b_user_id=side_b_user_id,
            side_b_alter_id=side_b_alter_id,
            past_life=past_life,
            request_options=request_options,
        )
        return _response.data

    async def delete_relationship(
        self, relationship_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        relationship_id : str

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
            await client.relationships.delete_relationship(
                relationship_id="relationshipId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_relationship(relationship_id, request_options=request_options)
        return _response.data

    async def update_relationship(
        self,
        relationship_id: str,
        *,
        relation_type: typing.Optional[str] = OMIT,
        side_a_user_id: typing.Optional[str] = OMIT,
        side_a_alter_id: typing.Optional[str] = OMIT,
        side_b_user_id: typing.Optional[str] = OMIT,
        side_b_alter_id: typing.Optional[str] = OMIT,
        past_life: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Relationship:
        """
        Parameters
        ----------
        relationship_id : str

        relation_type : typing.Optional[str]

        side_a_user_id : typing.Optional[str]

        side_a_alter_id : typing.Optional[str]

        side_b_user_id : typing.Optional[str]

        side_b_alter_id : typing.Optional[str]

        past_life : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Relationship
            Updated relationship

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.relationships.update_relationship(
                relationship_id="relationshipId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_relationship(
            relationship_id,
            relation_type=relation_type,
            side_a_user_id=side_a_user_id,
            side_a_alter_id=side_a_alter_id,
            side_b_user_id=side_b_user_id,
            side_b_alter_id=side_b_alter_id,
            past_life=past_life,
            request_options=request_options,
        )
        return _response.data
