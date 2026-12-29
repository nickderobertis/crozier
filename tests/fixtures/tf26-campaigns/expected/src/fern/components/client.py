

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.category_out import CategoryOut
from ..types.components_response import ComponentsResponse
from .raw_client import AsyncRawComponentsClient, RawComponentsClient


class ComponentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawComponentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawComponentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawComponentsClient
        """
        return self._raw_client

    def all_categories(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[CategoryOut]:
        """
        Every topic page, and whether a producer has filled it yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CategoryOut]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components.all_categories()
        """
        _response = self._raw_client.all_categories(request_options=request_options)
        return _response.data

    def category_components(
        self, category: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComponentsResponse:
        """
        The ordered components for one topic page.

        An unknown category 404s naming the valid ones. A known category with no
        fixture answers 200 with an empty list: "this page has no content yet" is
        an answer, not a failure, and the UI has a state for it.

        Parameters
        ----------
        category : str
            A key from GET /api/components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComponentsResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.components.category_components(
            category="category",
        )
        """
        _response = self._raw_client.category_components(category, request_options=request_options)
        return _response.data


class AsyncComponentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawComponentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawComponentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawComponentsClient
        """
        return self._raw_client

    async def all_categories(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CategoryOut]:
        """
        Every topic page, and whether a producer has filled it yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CategoryOut]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components.all_categories()


        asyncio.run(main())
        """
        _response = await self._raw_client.all_categories(request_options=request_options)
        return _response.data

    async def category_components(
        self, category: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ComponentsResponse:
        """
        The ordered components for one topic page.

        An unknown category 404s naming the valid ones. A known category with no
        fixture answers 200 with an empty list: "this page has no content yet" is
        an answer, not a failure, and the UI has a state for it.

        Parameters
        ----------
        category : str
            A key from GET /api/components.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ComponentsResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.components.category_components(
                category="category",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.category_components(category, request_options=request_options)
        return _response.data
