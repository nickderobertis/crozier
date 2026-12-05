

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.nws_zone_id import NwsZoneId
from ..types.observation_collection_geo_json import ObservationCollectionGeoJson
from ..types.observation_geo_json import ObservationGeoJson
from ..types.time import Time
from .raw_client import AsyncRawConditionsClient, RawConditionsClient


class ConditionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConditionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConditionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConditionsClient
        """
        return self._raw_client

    def get_observations(
        self,
        station_id: str,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationCollectionGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationCollectionGeoJson
            A collection of observation records.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.conditions.get_observations(
            station_id="KORD",
            start="0419",
            end="0419",
        )
        """
        _response = self._raw_client.get_observations(
            station_id, start=start, end=end, limit=limit, request_options=request_options
        )
        return _response.data

    def get_latest_observation(
        self,
        station_id: str,
        *,
        require_qc: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        require_qc : typing.Optional[bool]
            Require QC

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationGeoJson
            An observation record.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.conditions.get_latest_observation(
            station_id="KORD",
        )
        """
        _response = self._raw_client.get_latest_observation(
            station_id, require_qc=require_qc, request_options=request_options
        )
        return _response.data

    def get_observation(
        self, station_id: str, timestamp: dt.datetime, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ObservationGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        timestamp : dt.datetime
            Timestamp of requested observation (YYYY-MM-DDThh:mm:ssZ or YYYY-MM-DDThh:mm:ss+hh:mm)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationGeoJson
            An observation record.

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.conditions.get_observation(
            station_id="KORD",
            timestamp=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.get_observation(station_id, timestamp, request_options=request_options)
        return _response.data

    def get_zone_observations(
        self,
        zone_id: NwsZoneId,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationCollectionGeoJson:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationCollectionGeoJson
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.conditions.get_zone_observations(
            zone_id="zoneId",
            start="0419",
            end="0419",
        )
        """
        _response = self._raw_client.get_zone_observations(
            zone_id, start=start, end=end, limit=limit, request_options=request_options
        )
        return _response.data


class AsyncConditionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConditionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConditionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConditionsClient
        """
        return self._raw_client

    async def get_observations(
        self,
        station_id: str,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationCollectionGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationCollectionGeoJson
            A collection of observation records.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.conditions.get_observations(
                station_id="KORD",
                start="0419",
                end="0419",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_observations(
            station_id, start=start, end=end, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_latest_observation(
        self,
        station_id: str,
        *,
        require_qc: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        require_qc : typing.Optional[bool]
            Require QC

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationGeoJson
            An observation record.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.conditions.get_latest_observation(
                station_id="KORD",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_latest_observation(
            station_id, require_qc=require_qc, request_options=request_options
        )
        return _response.data

    async def get_observation(
        self, station_id: str, timestamp: dt.datetime, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ObservationGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        timestamp : dt.datetime
            Timestamp of requested observation (YYYY-MM-DDThh:mm:ssZ or YYYY-MM-DDThh:mm:ss+hh:mm)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationGeoJson
            An observation record.

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.conditions.get_observation(
                station_id="KORD",
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_observation(station_id, timestamp, request_options=request_options)
        return _response.data

    async def get_zone_observations(
        self,
        zone_id: NwsZoneId,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationCollectionGeoJson:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationCollectionGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.conditions.get_zone_observations(
                zone_id="zoneId",
                start="0419",
                end="0419",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_zone_observations(
            zone_id, start=start, end=end, limit=limit, request_options=request_options
        )
        return _response.data
