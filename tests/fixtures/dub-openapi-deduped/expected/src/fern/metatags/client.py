

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMetatagsClient, RawMetatagsClient
from .types.get_metatags_response import GetMetatagsResponse


class MetatagsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetatagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetatagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetatagsClient
        """
        return self._raw_client

    def get_metatags(self, *, url: str, request_options: typing.Optional[RequestOptions] = None) -> GetMetatagsResponse:
        """
        Retrieve the metatags for a URL.

        Parameters
        ----------
        url : str
            The URL to retrieve metatags for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMetatagsResponse
            The retrieved metatags

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.metatags.get_metatags(
            url="https://dub.co",
        )
        """
        _response = self._raw_client.get_metatags(url=url, request_options=request_options)
        return _response.data


class AsyncMetatagsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetatagsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetatagsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetatagsClient
        """
        return self._raw_client

    async def get_metatags(
        self, *, url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetMetatagsResponse:
        """
        Retrieve the metatags for a URL.

        Parameters
        ----------
        url : str
            The URL to retrieve metatags for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMetatagsResponse
            The retrieved metatags

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.metatags.get_metatags(
                url="https://dub.co",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_metatags(url=url, request_options=request_options)
        return _response.data
