

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bulk_picture_tags_response import BulkPictureTagsResponse
from ..types.list_picture_tags_response import ListPictureTagsResponse
from ..types.picture_tags_response import PictureTagsResponse
from ..types.tag_count_response import TagCountResponse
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

    def list_picture_tags(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListPictureTagsResponse:
        """
        Returns all tags currently attached to a picture.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListPictureTagsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.list_picture_tags(
            id="1",
        )
        """
        _response = self._raw_client.list_picture_tags(id, request_options=request_options)
        return _response.data

    def add_tag_to_picture(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Adds a tag to a picture and removes empty-tag sentinel when appropriate.

        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.add_tag_to_picture(
            id="1",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.add_tag_to_picture(id, request=request, request_options=request_options)
        return _response.data

    def clear_all_tags_on_picture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Removes all tags from a picture in a single operation and restores the empty-tag sentinel.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.clear_all_tags_on_picture(
            id="1",
        )
        """
        _response = self._raw_client.clear_all_tags_on_picture(id, request_options=request_options)
        return _response.data

    def remove_tag_from_picture(
        self, id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Removes one tag from a picture by numeric tag id and restores empty-tag sentinel when needed.

        Parameters
        ----------
        id : str

        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.remove_tag_from_picture(
            id="1",
            tag_id="1",
        )
        """
        _response = self._raw_client.remove_tag_from_picture(id, tag_id, request_options=request_options)
        return _response.data

    def remove_tag_from_picture_everywhere(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Removes a tag value from the picture and its face/hand associations for that picture.

        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.remove_tag_from_picture_everywhere(
            id="1",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.remove_tag_from_picture_everywhere(
            id, request=request, request_options=request_options
        )
        return _response.data

    def list_all_tags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TagCountResponse]:
        """
        Returns all unique tag values with their usage count, sorted by count descending then alphabetically.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagCountResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.list_all_tags()
        """
        _response = self._raw_client.list_all_tags(request_options=request_options)
        return _response.data

    def bulk_fetch_tags(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[BulkPictureTagsResponse]:
        """
        Returns tags for each requested picture id. At most 200 ids accepted per call.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkPictureTagsResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tags.bulk_fetch_tags()
        """
        _response = self._raw_client.bulk_fetch_tags(picture_ids=picture_ids, request_options=request_options)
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

    async def list_picture_tags(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListPictureTagsResponse:
        """
        Returns all tags currently attached to a picture.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListPictureTagsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.list_picture_tags(
                id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_picture_tags(id, request_options=request_options)
        return _response.data

    async def add_tag_to_picture(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Adds a tag to a picture and removes empty-tag sentinel when appropriate.

        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.add_tag_to_picture(
                id="1",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_tag_to_picture(id, request=request, request_options=request_options)
        return _response.data

    async def clear_all_tags_on_picture(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Removes all tags from a picture in a single operation and restores the empty-tag sentinel.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.clear_all_tags_on_picture(
                id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_all_tags_on_picture(id, request_options=request_options)
        return _response.data

    async def remove_tag_from_picture(
        self, id: str, tag_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Removes one tag from a picture by numeric tag id and restores empty-tag sentinel when needed.

        Parameters
        ----------
        id : str

        tag_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.remove_tag_from_picture(
                id="1",
                tag_id="1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_tag_from_picture(id, tag_id, request_options=request_options)
        return _response.data

    async def remove_tag_from_picture_everywhere(
        self, id: str, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> PictureTagsResponse:
        """
        Removes a tag value from the picture and its face/hand associations for that picture.

        Parameters
        ----------
        id : str

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PictureTagsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.remove_tag_from_picture_everywhere(
                id="1",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_tag_from_picture_everywhere(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def list_all_tags(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TagCountResponse]:
        """
        Returns all unique tag values with their usage count, sorted by count descending then alphabetically.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagCountResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.list_all_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_tags(request_options=request_options)
        return _response.data

    async def bulk_fetch_tags(
        self,
        *,
        picture_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[BulkPictureTagsResponse]:
        """
        Returns tags for each requested picture id. At most 200 ids accepted per call.

        Parameters
        ----------
        picture_ids : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BulkPictureTagsResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tags.bulk_fetch_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_fetch_tags(picture_ids=picture_ids, request_options=request_options)
        return _response.data
