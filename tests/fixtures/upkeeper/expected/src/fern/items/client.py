

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_detail_response import BaseDetailResponse
from ..types.json_dict_input import JsonDictInput
from ..types.tracked_item_response import TrackedItemResponse
from .raw_client import AsyncRawItemsClient, RawItemsClient


OMIT = typing.cast(typing.Any, ...)


class ItemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawItemsClient
        """
        return self._raw_client

    def list_tracked_items(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TrackedItemResponse]:
        """
        Endpoint to list all tracked items.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TrackedItemResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.items.list_tracked_items()
        """
        _response = self._raw_client.list_tracked_items(request_options=request_options)
        return _response.data

    def create_tracked_item(
        self,
        *,
        name: str,
        attributes: JsonDictInput,
        location: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackedItemResponse:
        """
        Endpoint to create a new tracked item.

        Parameters
        ----------
        name : str

        attributes : JsonDictInput

        location : typing.Optional[str]

        notes : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackedItemResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.items.create_tracked_item(
            name="name",
            attributes={},
        )
        """
        _response = self._raw_client.create_tracked_item(
            name=name, attributes=attributes, location=location, notes=notes, slug=slug, request_options=request_options
        )
        return _response.data

    def get_tracked_item(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TrackedItemResponse:
        """
        Endpoint to get a tracked item by its slug.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackedItemResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.items.get_tracked_item(
            slug="slug",
        )
        """
        _response = self._raw_client.get_tracked_item(slug, request_options=request_options)
        return _response.data

    def delete_tracked_item(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseDetailResponse:
        """
        Endpoint to delete a tracked item by its slug.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseDetailResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.items.delete_tracked_item(
            slug="slug",
        )
        """
        _response = self._raw_client.delete_tracked_item(slug, request_options=request_options)
        return _response.data

    def update_tracked_item(
        self,
        slug_: str,
        *,
        name: str,
        attributes: JsonDictInput,
        update_slug: typing.Optional[bool] = None,
        location: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackedItemResponse:
        """
        Endpoint to update an existing tracked item.

        Parameters
        ----------
        slug_ : str

        name : str

        attributes : JsonDictInput

        update_slug : typing.Optional[bool]

        location : typing.Optional[str]

        notes : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackedItemResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.items.update_tracked_item(
            slug_="slug",
            name="name",
            attributes={},
        )
        """
        _response = self._raw_client.update_tracked_item(
            slug_,
            name=name,
            attributes=attributes,
            update_slug=update_slug,
            location=location,
            notes=notes,
            slug=slug,
            request_options=request_options,
        )
        return _response.data


class AsyncItemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawItemsClient
        """
        return self._raw_client

    async def list_tracked_items(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TrackedItemResponse]:
        """
        Endpoint to list all tracked items.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TrackedItemResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.items.list_tracked_items()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tracked_items(request_options=request_options)
        return _response.data

    async def create_tracked_item(
        self,
        *,
        name: str,
        attributes: JsonDictInput,
        location: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackedItemResponse:
        """
        Endpoint to create a new tracked item.

        Parameters
        ----------
        name : str

        attributes : JsonDictInput

        location : typing.Optional[str]

        notes : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackedItemResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.items.create_tracked_item(
                name="name",
                attributes={},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tracked_item(
            name=name, attributes=attributes, location=location, notes=notes, slug=slug, request_options=request_options
        )
        return _response.data

    async def get_tracked_item(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TrackedItemResponse:
        """
        Endpoint to get a tracked item by its slug.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackedItemResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.items.get_tracked_item(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tracked_item(slug, request_options=request_options)
        return _response.data

    async def delete_tracked_item(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseDetailResponse:
        """
        Endpoint to delete a tracked item by its slug.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseDetailResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.items.delete_tracked_item(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tracked_item(slug, request_options=request_options)
        return _response.data

    async def update_tracked_item(
        self,
        slug_: str,
        *,
        name: str,
        attributes: JsonDictInput,
        update_slug: typing.Optional[bool] = None,
        location: typing.Optional[str] = OMIT,
        notes: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackedItemResponse:
        """
        Endpoint to update an existing tracked item.

        Parameters
        ----------
        slug_ : str

        name : str

        attributes : JsonDictInput

        update_slug : typing.Optional[bool]

        location : typing.Optional[str]

        notes : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackedItemResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.items.update_tracked_item(
                slug_="slug",
                name="name",
                attributes={},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tracked_item(
            slug_,
            name=name,
            attributes=attributes,
            update_slug=update_slug,
            location=location,
            notes=notes,
            slug=slug,
            request_options=request_options,
        )
        return _response.data
