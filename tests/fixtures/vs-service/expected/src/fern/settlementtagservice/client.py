

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.google_type_color import GoogleTypeColor
from ..types.settlement_v1get_tags_by_ids_response import SettlementV1GetTagsByIdsResponse
from ..types.settlement_v1get_tags_response import SettlementV1GetTagsResponse
from ..types.settlement_v1settlement_tag import SettlementV1SettlementTag
from .raw_client import AsyncRawSettlementtagserviceClient, RawSettlementtagserviceClient


OMIT = typing.cast(typing.Any, ...)


class SettlementtagserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettlementtagserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettlementtagserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettlementtagserviceClient
        """
        return self._raw_client

    def gettags(self, *, request_options: typing.Optional[RequestOptions] = None) -> SettlementV1GetTagsResponse:
        """
        List all tags.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetTagsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementtagservice.gettags()
        """
        _response = self._raw_client.gettags(request_options=request_options)
        return _response.data

    def createtag(
        self,
        *,
        name: str,
        color: GoogleTypeColor,
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1SettlementTag:
        """
        Create a new tag. Requires tags:create privilege.

         Errors:
           - INVALID_ARGUMENT (400): invalid tag fields (name, description, or color)
           - PERMISSION_DENIED (403): requires tags:create privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        color : GoogleTypeColor
            Color associated with the tag.

        id : typing.Optional[str]
            Unique identifier for the tag.

        description : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SettlementTag
            Success

        Examples
        --------
        from fern import FernApi, GoogleTypeColor

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementtagservice.createtag(
            name="name",
            color=GoogleTypeColor(),
        )
        """
        _response = self._raw_client.createtag(
            name=name, color=color, id=id, description=description, request_options=request_options
        )
        return _response.data

    def gettag(
        self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1SettlementTag:
        """
        Get a tag by ID.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SettlementTag
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementtagservice.gettag(
            tag_id="tag_id",
        )
        """
        _response = self._raw_client.gettag(tag_id, request_options=request_options)
        return _response.data

    def deletetag(self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GoogleProtobufEmpty:
        """
        Soft-delete a tag by ID. Requires tags:delete privilege.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - PERMISSION_DENIED (403): requires tags:delete privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementtagservice.deletetag(
            tag_id="tag_id",
        )
        """
        _response = self._raw_client.deletetag(tag_id, request_options=request_options)
        return _response.data

    def gettagsbyids(
        self, *, tag_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetTagsByIdsResponse:
        """
        Get multiple tags by their IDs in a single batch request.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetTagsByIdsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.settlementtagservice.gettagsbyids(
            tag_ids=["tag_ids"],
        )
        """
        _response = self._raw_client.gettagsbyids(tag_ids=tag_ids, request_options=request_options)
        return _response.data


class AsyncSettlementtagserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettlementtagserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettlementtagserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettlementtagserviceClient
        """
        return self._raw_client

    async def gettags(self, *, request_options: typing.Optional[RequestOptions] = None) -> SettlementV1GetTagsResponse:
        """
        List all tags.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetTagsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementtagservice.gettags()


        asyncio.run(main())
        """
        _response = await self._raw_client.gettags(request_options=request_options)
        return _response.data

    async def createtag(
        self,
        *,
        name: str,
        color: GoogleTypeColor,
        id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SettlementV1SettlementTag:
        """
        Create a new tag. Requires tags:create privilege.

         Errors:
           - INVALID_ARGUMENT (400): invalid tag fields (name, description, or color)
           - PERMISSION_DENIED (403): requires tags:create privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        name : str

        color : GoogleTypeColor
            Color associated with the tag.

        id : typing.Optional[str]
            Unique identifier for the tag.

        description : typing.Optional[str]
            (OPTIONAL)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SettlementTag
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GoogleTypeColor

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementtagservice.createtag(
                name="name",
                color=GoogleTypeColor(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createtag(
            name=name, color=color, id=id, description=description, request_options=request_options
        )
        return _response.data

    async def gettag(
        self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1SettlementTag:
        """
        Get a tag by ID.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1SettlementTag
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementtagservice.gettag(
                tag_id="tag_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gettag(tag_id, request_options=request_options)
        return _response.data

    async def deletetag(
        self, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoogleProtobufEmpty:
        """
        Soft-delete a tag by ID. Requires tags:delete privilege.

         Errors:
           - NOT_FOUND (404): tag not found
           - INVALID_ARGUMENT (400): invalid tag_id format
           - PERMISSION_DENIED (403): requires tags:delete privilege
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementtagservice.deletetag(
                tag_id="tag_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletetag(tag_id, request_options=request_options)
        return _response.data

    async def gettagsbyids(
        self, *, tag_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> SettlementV1GetTagsByIdsResponse:
        """
        Get multiple tags by their IDs in a single batch request.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        tag_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SettlementV1GetTagsByIdsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.settlementtagservice.gettagsbyids(
                tag_ids=["tag_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gettagsbyids(tag_ids=tag_ids, request_options=request_options)
        return _response.data
