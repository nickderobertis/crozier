

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.beacon import Beacon
from .raw_client import AsyncRawBeaconsClient, RawBeaconsClient


OMIT = typing.cast(typing.Any, ...)


class BeaconsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBeaconsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBeaconsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBeaconsClient
        """
        return self._raw_client

    def raise_beacon(self, *, request: Beacon, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Beacon

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import Beacon_Steady, BeaconLens, BeaconSignal, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.beacons.raise_beacon(
            request=Beacon_Steady(
                lens=BeaconLens(
                    tint="tint",
                ),
                name="string",
                signal=BeaconSignal.GUIDE,
            ),
        )
        """
        _response = self._raw_client.raise_beacon(request=request, request_options=request_options)
        return _response.data

    def retune_beacon(
        self, beacon: str, *, request: Beacon, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        beacon : str

        request : Beacon

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import Beacon_Steady, BeaconLens, BeaconSignal, FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.beacons.retune_beacon(
            beacon="beacon",
            request=Beacon_Steady(
                lens=BeaconLens(
                    tint="tint",
                ),
                name="string",
                signal=BeaconSignal.GUIDE,
            ),
        )
        """
        _response = self._raw_client.retune_beacon(beacon, request=request, request_options=request_options)
        return _response.data


class AsyncBeaconsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBeaconsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBeaconsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBeaconsClient
        """
        return self._raw_client

    async def raise_beacon(self, *, request: Beacon, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request : Beacon

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Beacon_Steady, BeaconLens, BeaconSignal

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beacons.raise_beacon(
                request=Beacon_Steady(
                    lens=BeaconLens(
                        tint="tint",
                    ),
                    name="string",
                    signal=BeaconSignal.GUIDE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.raise_beacon(request=request, request_options=request_options)
        return _response.data

    async def retune_beacon(
        self, beacon: str, *, request: Beacon, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        beacon : str

        request : Beacon

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Beacon_Steady, BeaconLens, BeaconSignal

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.beacons.retune_beacon(
                beacon="beacon",
                request=Beacon_Steady(
                    lens=BeaconLens(
                        tint="tint",
                    ),
                    name="string",
                    signal=BeaconSignal.GUIDE,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.retune_beacon(beacon, request=request, request_options=request_options)
        return _response.data
