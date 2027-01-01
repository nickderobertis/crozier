

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.dfsp_create import DfspCreate
from ..types.monetary_zone import MonetaryZone
from .raw_client import AsyncRawMonetaryzonesClient, RawMonetaryzonesClient


class MonetaryzonesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMonetaryzonesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMonetaryzonesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMonetaryzonesClient
        """
        return self._raw_client

    def get_monetary_zones(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MonetaryZone]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MonetaryZone]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.monetaryzones.get_monetary_zones()
        """
        _response = self._raw_client.get_monetary_zones(request_options=request_options)
        return _response.data

    def get_dfsps_by_monetary_zones(
        self, monetary_zone_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspCreate]:
        """
        Parameters
        ----------
        monetary_zone_id : str
            ID of monetaryZone

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspCreate]
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.monetaryzones.get_dfsps_by_monetary_zones(
            monetary_zone_id="monetaryZoneId",
        )
        """
        _response = self._raw_client.get_dfsps_by_monetary_zones(monetary_zone_id, request_options=request_options)
        return _response.data


class AsyncMonetaryzonesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMonetaryzonesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMonetaryzonesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMonetaryzonesClient
        """
        return self._raw_client

    async def get_monetary_zones(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MonetaryZone]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MonetaryZone]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.monetaryzones.get_monetary_zones()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_monetary_zones(request_options=request_options)
        return _response.data

    async def get_dfsps_by_monetary_zones(
        self, monetary_zone_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[DfspCreate]:
        """
        Parameters
        ----------
        monetary_zone_id : str
            ID of monetaryZone

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[DfspCreate]
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.monetaryzones.get_dfsps_by_monetary_zones(
                monetary_zone_id="monetaryZoneId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dfsps_by_monetary_zones(
            monetary_zone_id, request_options=request_options
        )
        return _response.data
