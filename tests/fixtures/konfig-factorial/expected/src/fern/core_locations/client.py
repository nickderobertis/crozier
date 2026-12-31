

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.location import Location
from .raw_client import AsyncRawCoreLocationsClient, RawCoreLocationsClient


class CoreLocationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreLocationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreLocationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreLocationsClient
        """
        return self._raw_client

    def get_all_locations(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Location]:
        """
        Get all locations

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Location]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_locations.get_all_locations()
        """
        _response = self._raw_client.get_all_locations(request_options=request_options)
        return _response.data

    def get_a_location_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Location:
        """
        Get a Location by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Location
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_locations.get_a_location_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_location_by_id(id, request_options=request_options)
        return _response.data


class AsyncCoreLocationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreLocationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreLocationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreLocationsClient
        """
        return self._raw_client

    async def get_all_locations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Location]:
        """
        Get all locations

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Location]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_locations.get_all_locations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_locations(request_options=request_options)
        return _response.data

    async def get_a_location_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Location:
        """
        Get a Location by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Location
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_locations.get_a_location_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_location_by_id(id, request_options=request_options)
        return _response.data
