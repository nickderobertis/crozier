

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.base_detail_response import BaseDetailResponse
from ..types.tag_response import TagResponse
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

    def list_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TagResponse]:
        """
        Endpoint to list all tags.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.tags.list_tags()
        """
        _response = self._raw_client.list_tags(request_options=request_options)
        return _response.data

    def create_tag(
        self, *, name: str, slug: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> TagResponse:
        """
        Endpoint to create a new tag.

        Parameters
        ----------
        name : str

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.tags.create_tag(
            name="name",
        )
        """
        _response = self._raw_client.create_tag(name=name, slug=slug, request_options=request_options)
        return _response.data

    def get_tag(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> TagResponse:
        """
        Endpoint to retrieve a tag by its slug.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.tags.get_tag(
            slug="slug",
        )
        """
        _response = self._raw_client.get_tag(slug, request_options=request_options)
        return _response.data

    def delete_tag(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> BaseDetailResponse:
        """
        Endpoint to delete a tag by its slug.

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
        client.tags.delete_tag(
            slug="slug",
        )
        """
        _response = self._raw_client.delete_tag(slug, request_options=request_options)
        return _response.data

    def update_tag(
        self,
        slug_: str,
        *,
        name: str,
        update_slug: typing.Optional[bool] = None,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagResponse:
        """
        Endpoint to update an existing tag.

        Parameters
        ----------
        slug_ : str

        name : str

        update_slug : typing.Optional[bool]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.tags.update_tag(
            slug_="slug",
            name="name",
        )
        """
        _response = self._raw_client.update_tag(
            slug_, name=name, update_slug=update_slug, slug=slug, request_options=request_options
        )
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

    async def list_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TagResponse]:
        """
        Endpoint to list all tags.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TagResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tags.list_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tags(request_options=request_options)
        return _response.data

    async def create_tag(
        self, *, name: str, slug: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> TagResponse:
        """
        Endpoint to create a new tag.

        Parameters
        ----------
        name : str

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tags.create_tag(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_tag(name=name, slug=slug, request_options=request_options)
        return _response.data

    async def get_tag(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> TagResponse:
        """
        Endpoint to retrieve a tag by its slug.

        Parameters
        ----------
        slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tags.get_tag(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tag(slug, request_options=request_options)
        return _response.data

    async def delete_tag(
        self, slug: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BaseDetailResponse:
        """
        Endpoint to delete a tag by its slug.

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
            await client.tags.delete_tag(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_tag(slug, request_options=request_options)
        return _response.data

    async def update_tag(
        self,
        slug_: str,
        *,
        name: str,
        update_slug: typing.Optional[bool] = None,
        slug: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TagResponse:
        """
        Endpoint to update an existing tag.

        Parameters
        ----------
        slug_ : str

        name : str

        update_slug : typing.Optional[bool]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TagResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.tags.update_tag(
                slug_="slug",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tag(
            slug_, name=name, update_slug=update_slug, slug=slug, request_options=request_options
        )
        return _response.data
