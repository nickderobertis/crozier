

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.news_v1list_news_response import NewsV1ListNewsResponse
from ..types.news_v1mark_news_viewed_response import NewsV1MarkNewsViewedResponse
from ..types.news_v1news import NewsV1News
from .raw_client import AsyncRawNewsserviceClient, RawNewsserviceClient


OMIT = typing.cast(typing.Any, ...)


class NewsserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNewsserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNewsserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNewsserviceClient
        """
        return self._raw_client

    def listnews(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NewsV1ListNewsResponse:
        """
        List news with pagination.

         Default page size is 15, maximum is 50.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_size : typing.Optional[int]
            The maximum number of news to return. The service may return fewer than
             this value.
             If unspecified, at most 15 news will be returned.
             The maximum value is 50; values above 50 will be coerced to 50.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListBooks` call.
             Provide this to retrieve the subsequent page.

             When paginating, all other parameters provided to `ListBooks` must match
             the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1ListNewsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.newsservice.listnews()
        """
        _response = self._raw_client.listnews(
            page_size=page_size, page_token=page_token, request_options=request_options
        )
        return _response.data

    def createnews(
        self,
        *,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        preview: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NewsV1News:
        """
        Create a news entry. Requires admin privileges.

         Preview image is stored as WebP. Broadcasts a notification to all users.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): storage or database failure

        Parameters
        ----------
        title : typing.Optional[str]

        content : typing.Optional[str]

        preview : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1News
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.newsservice.createnews()
        """
        _response = self._raw_client.createnews(
            title=title, content=content, preview=preview, request_options=request_options
        )
        return _response.data

    def getnews(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> NewsV1News:
        """
        Get a specific news entry by ID.

         Errors:
           - NOT_FOUND (404): news not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1News
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.newsservice.getnews(
            id="id",
        )
        """
        _response = self._raw_client.getnews(id, request_options=request_options)
        return _response.data

    def deletenews(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GoogleProtobufEmpty:
        """
        Delete a news entry by ID. Requires admin privileges.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to delete.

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
        client.newsservice.deletenews(
            id="id",
        )
        """
        _response = self._raw_client.deletenews(id, request_options=request_options)
        return _response.data

    def marknewsviewed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NewsV1MarkNewsViewedResponse:
        """
        Mark a news item as viewed by the authenticated user. Increments view count once per user.
         Returns the updated view count.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1MarkNewsViewedResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.newsservice.marknewsviewed(
            id="id",
        )
        """
        _response = self._raw_client.marknewsviewed(id, request_options=request_options)
        return _response.data


class AsyncNewsserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNewsserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNewsserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNewsserviceClient
        """
        return self._raw_client

    async def listnews(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NewsV1ListNewsResponse:
        """
        List news with pagination.

         Default page size is 15, maximum is 50.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_size : typing.Optional[int]
            The maximum number of news to return. The service may return fewer than
             this value.
             If unspecified, at most 15 news will be returned.
             The maximum value is 50; values above 50 will be coerced to 50.

        page_token : typing.Optional[str]
            A page token, received from a previous `ListBooks` call.
             Provide this to retrieve the subsequent page.

             When paginating, all other parameters provided to `ListBooks` must match
             the call that provided the page token.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1ListNewsResponse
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
            await client.newsservice.listnews()


        asyncio.run(main())
        """
        _response = await self._raw_client.listnews(
            page_size=page_size, page_token=page_token, request_options=request_options
        )
        return _response.data

    async def createnews(
        self,
        *,
        title: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        preview: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NewsV1News:
        """
        Create a news entry. Requires admin privileges.

         Preview image is stored as WebP. Broadcasts a notification to all users.

         Errors:
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): storage or database failure

        Parameters
        ----------
        title : typing.Optional[str]

        content : typing.Optional[str]

        preview : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1News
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
            await client.newsservice.createnews()


        asyncio.run(main())
        """
        _response = await self._raw_client.createnews(
            title=title, content=content, preview=preview, request_options=request_options
        )
        return _response.data

    async def getnews(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> NewsV1News:
        """
        Get a specific news entry by ID.

         Errors:
           - NOT_FOUND (404): news not found
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to retrieve.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1News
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
            await client.newsservice.getnews(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getnews(id, request_options=request_options)
        return _response.data

    async def deletenews(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoogleProtobufEmpty:
        """
        Delete a news entry by ID. Requires admin privileges.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - PERMISSION_DENIED (403): insufficient privileges
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item to delete.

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
            await client.newsservice.deletenews(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deletenews(id, request_options=request_options)
        return _response.data

    async def marknewsviewed(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NewsV1MarkNewsViewedResponse:
        """
        Mark a news item as viewed by the authenticated user. Increments view count once per user.
         Returns the updated view count.

         Errors:
           - NOT_FOUND (404): news not found
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The unique identifier of the news item.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NewsV1MarkNewsViewedResponse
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
            await client.newsservice.marknewsviewed(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.marknewsviewed(id, request_options=request_options)
        return _response.data
