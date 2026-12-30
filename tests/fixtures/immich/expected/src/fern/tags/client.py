

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_id_response_dto import BulkIdResponseDto
from ..types.tag_bulk_assets_response_dto import TagBulkAssetsResponseDto
from ..types.tag_response_dto import TagResponseDto
from .raw_client import AsyncRawTagsClient, RawTagsClient


OMIT = typing.cast(typing.Any, ...)


class TagsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTagsClient
        """
        return self._raw_client

    def get_all_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TagResponseDto]:
        """
        Retrieve a list of all tags.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.get_all_tags()
        """
        _response = self._raw_client.get_all_tags(request_options=request_options)
        return _response.data

    def create_tag(
        self,
        *,
        name: str,
        color: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagResponseDto:
        """
        Create a new tag by providing a name and optional color.

        Parameters
        ----------
        name : str
            Tag name

        color : typing.Optional[str]
            Tag color (hex)

        parent_id : typing.Optional[str]
            Parent tag ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.create_tag(
            name="name",
        )
        """
        _response = self._raw_client.create_tag(
            name=name, color=color, parent_id=parent_id, request_options=request_options
        )
        return _response.data

    def upsert_tags(
        self, *, tags: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TagResponseDto]:
        """
        Create or update multiple tags in a single request.

        Parameters
        ----------
        tags : typing.Sequence[str]
            Tag names to upsert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.upsert_tags(
            tags=["tags"],
        )
        """
        _response = self._raw_client.upsert_tags(tags=tags, request_options=request_options)
        return _response.data

    def bulk_tag_assets(
        self,
        *,
        asset_ids: typing.Sequence[str],
        tag_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagBulkAssetsResponseDto:
        """
        Add multiple tags to multiple assets in a single request.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        tag_ids : typing.Sequence[str]
            Tag IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagBulkAssetsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.bulk_tag_assets(
            asset_ids=["assetIds"],
            tag_ids=["tagIds"],
        )
        """
        _response = self._raw_client.bulk_tag_assets(
            asset_ids=asset_ids, tag_ids=tag_ids, request_options=request_options
        )
        return _response.data

    def get_tag_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TagResponseDto:
        """
        Retrieve a specific tag by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.get_tag_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_tag_by_id(id, request_options=request_options)
        return _response.data

    def update_tag(
        self,
        id: str,
        *,
        color: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagResponseDto:
        """
        Update an existing tag identified by its ID.

        Parameters
        ----------
        id : str

        color : typing.Optional[str]
            Tag color (hex)

        name : typing.Optional[str]
            Tag name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.update_tag(
            id="id",
        )
        """
        _response = self._raw_client.update_tag(id, color=color, name=name, request_options=request_options)
        return _response.data

    def delete_tag(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific tag by its ID.

        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )
        client.tags.delete_tag(
            id="id",
        )
        """
        _response = self._raw_client.delete_tag(id, request_options=request_options)
        return _response.data

    def tag_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Add a tag to all the specified assets.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.tag_assets(
            id="id",
            ids=["ids"],
        )
        """
        _response = self._raw_client.tag_assets(id, ids=ids, request_options=request_options)
        return _response.data

    def untag_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Remove a tag from all the specified assets.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.tags.untag_assets(
            id="id",
            ids=["ids"],
        )
        """
        _response = self._raw_client.untag_assets(id, ids=ids, request_options=request_options)
        return _response.data


class AsyncTagsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTagsClient
        """
        return self._raw_client

    async def get_all_tags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TagResponseDto]:
        """
        Retrieve a list of all tags.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.get_all_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_tags(request_options=request_options)
        return _response.data

    async def create_tag(
        self,
        *,
        name: str,
        color: typing.Optional[str] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagResponseDto:
        """
        Create a new tag by providing a name and optional color.

        Parameters
        ----------
        name : str
            Tag name

        color : typing.Optional[str]
            Tag color (hex)

        parent_id : typing.Optional[str]
            Parent tag ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.create_tag(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tag(
            name=name, color=color, parent_id=parent_id, request_options=request_options
        )
        return _response.data

    async def upsert_tags(
        self, *, tags: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TagResponseDto]:
        """
        Create or update multiple tags in a single request.

        Parameters
        ----------
        tags : typing.Sequence[str]
            Tag names to upsert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.upsert_tags(
                tags=["tags"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_tags(tags=tags, request_options=request_options)
        return _response.data

    async def bulk_tag_assets(
        self,
        *,
        asset_ids: typing.Sequence[str],
        tag_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagBulkAssetsResponseDto:
        """
        Add multiple tags to multiple assets in a single request.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        tag_ids : typing.Sequence[str]
            Tag IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagBulkAssetsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.bulk_tag_assets(
                asset_ids=["assetIds"],
                tag_ids=["tagIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_tag_assets(
            asset_ids=asset_ids, tag_ids=tag_ids, request_options=request_options
        )
        return _response.data

    async def get_tag_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TagResponseDto:
        """
        Retrieve a specific tag by its ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.get_tag_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tag_by_id(id, request_options=request_options)
        return _response.data

    async def update_tag(
        self,
        id: str,
        *,
        color: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagResponseDto:
        """
        Update an existing tag identified by its ID.

        Parameters
        ----------
        id : str

        color : typing.Optional[str]
            Tag color (hex)

        name : typing.Optional[str]
            Tag name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.update_tag(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tag(id, color=color, name=name, request_options=request_options)
        return _response.data

    async def delete_tag(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific tag by its ID.

        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.delete_tag(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tag(id, request_options=request_options)
        return _response.data

    async def tag_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Add a tag to all the specified assets.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.tag_assets(
                id="id",
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.tag_assets(id, ids=ids, request_options=request_options)
        return _response.data

    async def untag_assets(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BulkIdResponseDto]:
        """
        Remove a tag from all the specified assets.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkIdResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.untag_assets(
                id="id",
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.untag_assets(id, ids=ids, request_options=request_options)
        return _response.data
