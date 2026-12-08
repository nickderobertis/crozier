

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.pagination import AsyncPager, SyncPager
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawShelvesClient, RawShelvesClient
from .types.inspect_shelves_response import InspectShelvesResponse


class ShelvesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawShelvesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawShelvesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawShelvesClient
        """
        return self._raw_client

    def inspect(
        self, *, cursor: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncPager[str, InspectShelvesResponse]:
        """
        Parameters
        ----------
        cursor : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[str, InspectShelvesResponse]
            Inventory.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.shelves.inspect()
        for item in response:
            yield item
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            yield page
        """
        return self._raw_client.inspect(cursor=cursor, request_options=request_options)


class AsyncShelvesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawShelvesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawShelvesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawShelvesClient
        """
        return self._raw_client

    async def inspect(
        self, *, cursor: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncPager[str, InspectShelvesResponse]:
        """
        Parameters
        ----------
        cursor : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[str, InspectShelvesResponse]
            Inventory.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            response = await client.shelves.inspect()
            async for item in response:
                yield item

            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                yield page


        asyncio.run(main())
        """
        return await self._raw_client.inspect(cursor=cursor, request_options=request_options)
