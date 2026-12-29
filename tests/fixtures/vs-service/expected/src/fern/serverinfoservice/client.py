

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.serverinfo_v1total_online_response import ServerinfoV1TotalOnlineResponse
from ..types.serverinfo_v1world_time_response import ServerinfoV1WorldTimeResponse
from .raw_client import AsyncRawServerinfoserviceClient, RawServerinfoserviceClient


class ServerinfoserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServerinfoserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServerinfoserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServerinfoserviceClient
        """
        return self._raw_client

    def totalonline(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerinfoV1TotalOnlineResponse:
        """
        Get the current and maximum player online counts.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerinfoV1TotalOnlineResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.serverinfoservice.totalonline()
        """
        _response = self._raw_client.totalonline(request_options=request_options)
        return _response.data

    def worldtime(self, *, request_options: typing.Optional[RequestOptions] = None) -> ServerinfoV1WorldTimeResponse:
        """
        Get the current in-game world time.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerinfoV1WorldTimeResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.serverinfoservice.worldtime()
        """
        _response = self._raw_client.worldtime(request_options=request_options)
        return _response.data


class AsyncServerinfoserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServerinfoserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServerinfoserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServerinfoserviceClient
        """
        return self._raw_client

    async def totalonline(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerinfoV1TotalOnlineResponse:
        """
        Get the current and maximum player online counts.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerinfoV1TotalOnlineResponse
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
            await client.serverinfoservice.totalonline()


        asyncio.run(main())
        """
        _response = await self._raw_client.totalonline(request_options=request_options)
        return _response.data

    async def worldtime(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerinfoV1WorldTimeResponse:
        """
        Get the current in-game world time.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerinfoV1WorldTimeResponse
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
            await client.serverinfoservice.worldtime()


        asyncio.run(main())
        """
        _response = await self._raw_client.worldtime(request_options=request_options)
        return _response.data
