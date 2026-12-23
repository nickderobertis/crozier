

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.guid import Guid
from ..types.reading import Reading
from .raw_client import AsyncRawReadingsClient, RawReadingsClient


OMIT = typing.cast(typing.Any, ...)


class ReadingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawReadingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawReadingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawReadingsClient
        """
        return self._raw_client

    def latest_reading(self, meter_id: Guid, *, request_options: typing.Optional[RequestOptions] = None) -> Reading:
        """
        Parameters
        ----------
        meter_id : Guid
            The meter the readings belong to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Reading
            The meter's latest reading.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.readings.latest_reading(
            meter_id="8d0cee08-23ad-4813-a779-ad8118ea0b91",
        )
        """
        _response = self._raw_client.latest_reading(meter_id, request_options=request_options)
        return _response.data

    def submit_readings(
        self,
        meter_id: Guid,
        *,
        readings: typing.Sequence[Reading],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        meter_id : Guid
            The meter the readings belong to.

        readings : typing.Sequence[Reading]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, Reading, Unit

        client = FernApi()
        client.readings.submit_readings(
            meter_id="8d0cee08-23ad-4813-a779-ad8118ea0b91",
            readings=[
                Reading(
                    value=1.1,
                    unit=Unit.KWH,
                )
            ],
        )
        """
        _response = self._raw_client.submit_readings(meter_id, readings=readings, request_options=request_options)
        return _response.data


class AsyncReadingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawReadingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawReadingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawReadingsClient
        """
        return self._raw_client

    async def latest_reading(
        self, meter_id: Guid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Reading:
        """
        Parameters
        ----------
        meter_id : Guid
            The meter the readings belong to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Reading
            The meter's latest reading.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.readings.latest_reading(
                meter_id="8d0cee08-23ad-4813-a779-ad8118ea0b91",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.latest_reading(meter_id, request_options=request_options)
        return _response.data

    async def submit_readings(
        self,
        meter_id: Guid,
        *,
        readings: typing.Sequence[Reading],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        meter_id : Guid
            The meter the readings belong to.

        readings : typing.Sequence[Reading]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Reading, Unit

        client = AsyncFernApi()


        async def main() -> None:
            await client.readings.submit_readings(
                meter_id="8d0cee08-23ad-4813-a779-ad8118ea0b91",
                readings=[
                    Reading(
                        value=1.1,
                        unit=Unit.KWH,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_readings(meter_id, readings=readings, request_options=request_options)
        return _response.data
