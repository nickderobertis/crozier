

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.iso8601duration import Iso8601Duration
from ..types.iso8601interval_two import Iso8601IntervalTwo
from .raw_client import AsyncRawRadarClient, RawRadarClient


class RadarClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRadarClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRadarClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRadarClient
        """
        return self._raw_client

    def get_radar_servers(
        self, *, reporting_host: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.radar.get_radar_servers()
        """
        _response = self._raw_client.get_radar_servers(reporting_host=reporting_host, request_options=request_options)
        return _response.data

    def get_radar_server(
        self,
        id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        id : str
            Server ID

        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.radar.get_radar_server(
            id="id",
        )
        """
        _response = self._raw_client.get_radar_server(
            id, reporting_host=reporting_host, request_options=request_options
        )
        return _response.data

    def get_radar_stations(
        self,
        *,
        station_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Limit results to a specific station type or types

        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        host : typing.Optional[str]
            Show latency info from specific LDM host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.radar.get_radar_stations()
        """
        _response = self._raw_client.get_radar_stations(
            station_type=station_type, reporting_host=reporting_host, host=host, request_options=request_options
        )
        return _response.data

    def get_radar_station_info(
        self,
        station_id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Radar station ID

        reporting_host : typing.Optional[str]
            Show RDA and latency info from specific reporting host

        host : typing.Optional[str]
            Show latency info from specific LDM host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.radar.get_radar_station_info(
            station_id="stationId",
        )
        """
        _response = self._raw_client.get_radar_station_info(
            station_id, reporting_host=reporting_host, host=host, request_options=request_options
        )
        return _response.data

    def get_radar_station_alarms(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Radar station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.radar.get_radar_station_alarms(
            station_id="stationId",
        )
        """
        _response = self._raw_client.get_radar_station_alarms(station_id, request_options=request_options)
        return _response.data

    def get_radar_station_queue(
        self,
        host: str,
        *,
        limit: typing.Optional[int] = None,
        arrived: typing.Optional[Iso8601IntervalTwo] = None,
        created: typing.Optional[Iso8601IntervalTwo] = None,
        published: typing.Optional[Iso8601IntervalTwo] = None,
        station: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        feed: typing.Optional[str] = None,
        resolution: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        host : str
            LDM host

        limit : typing.Optional[int]
            Limit

        arrived : typing.Optional[Iso8601IntervalTwo]
            Range for arrival time

        created : typing.Optional[Iso8601IntervalTwo]
            Range for creation time

        published : typing.Optional[Iso8601IntervalTwo]
            Range for publish time

        station : typing.Optional[str]
            Station identifier

        type : typing.Optional[str]
            Record type

        feed : typing.Optional[str]
            Originating product feed

        resolution : typing.Optional[int]
            Resolution version

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.radar.get_radar_station_queue(
            host="host",
            arrived="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
            created="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
            published="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
        )
        """
        _response = self._raw_client.get_radar_station_queue(
            host,
            limit=limit,
            arrived=arrived,
            created=created,
            published=published,
            station=station,
            type=type,
            feed=feed,
            resolution=resolution,
            request_options=request_options,
        )
        return _response.data

    def get_radar_profiler_info(
        self,
        station_id: str,
        *,
        time: typing.Optional[Iso8601IntervalTwo] = None,
        interval: typing.Optional[Iso8601Duration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Profiler station ID

        time : typing.Optional[Iso8601IntervalTwo]
            Time interval

        interval : typing.Optional[Iso8601Duration]
            Averaging interval

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.radar.get_radar_profiler_info(
            station_id="stationId",
            time="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
            interval="P2DT12H",
        )
        """
        _response = self._raw_client.get_radar_profiler_info(
            station_id, time=time, interval=interval, request_options=request_options
        )
        return _response.data


class AsyncRadarClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRadarClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRadarClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRadarClient
        """
        return self._raw_client

    async def get_radar_servers(
        self, *, reporting_host: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.radar.get_radar_servers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_radar_servers(
            reporting_host=reporting_host, request_options=request_options
        )
        return _response.data

    async def get_radar_server(
        self,
        id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        id : str
            Server ID

        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.radar.get_radar_server(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_radar_server(
            id, reporting_host=reporting_host, request_options=request_options
        )
        return _response.data

    async def get_radar_stations(
        self,
        *,
        station_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Limit results to a specific station type or types

        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        host : typing.Optional[str]
            Show latency info from specific LDM host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.radar.get_radar_stations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_radar_stations(
            station_type=station_type, reporting_host=reporting_host, host=host, request_options=request_options
        )
        return _response.data

    async def get_radar_station_info(
        self,
        station_id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Radar station ID

        reporting_host : typing.Optional[str]
            Show RDA and latency info from specific reporting host

        host : typing.Optional[str]
            Show latency info from specific LDM host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.radar.get_radar_station_info(
                station_id="stationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_radar_station_info(
            station_id, reporting_host=reporting_host, host=host, request_options=request_options
        )
        return _response.data

    async def get_radar_station_alarms(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Radar station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.radar.get_radar_station_alarms(
                station_id="stationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_radar_station_alarms(station_id, request_options=request_options)
        return _response.data

    async def get_radar_station_queue(
        self,
        host: str,
        *,
        limit: typing.Optional[int] = None,
        arrived: typing.Optional[Iso8601IntervalTwo] = None,
        created: typing.Optional[Iso8601IntervalTwo] = None,
        published: typing.Optional[Iso8601IntervalTwo] = None,
        station: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        feed: typing.Optional[str] = None,
        resolution: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        host : str
            LDM host

        limit : typing.Optional[int]
            Limit

        arrived : typing.Optional[Iso8601IntervalTwo]
            Range for arrival time

        created : typing.Optional[Iso8601IntervalTwo]
            Range for creation time

        published : typing.Optional[Iso8601IntervalTwo]
            Range for publish time

        station : typing.Optional[str]
            Station identifier

        type : typing.Optional[str]
            Record type

        feed : typing.Optional[str]
            Originating product feed

        resolution : typing.Optional[int]
            Resolution version

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.radar.get_radar_station_queue(
                host="host",
                arrived="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
                created="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
                published="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_radar_station_queue(
            host,
            limit=limit,
            arrived=arrived,
            created=created,
            published=published,
            station=station,
            type=type,
            feed=feed,
            resolution=resolution,
            request_options=request_options,
        )
        return _response.data

    async def get_radar_profiler_info(
        self,
        station_id: str,
        *,
        time: typing.Optional[Iso8601IntervalTwo] = None,
        interval: typing.Optional[Iso8601Duration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Profiler station ID

        time : typing.Optional[Iso8601IntervalTwo]
            Time interval

        interval : typing.Optional[Iso8601Duration]
            Averaging interval

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.radar.get_radar_profiler_info(
                station_id="stationId",
                time="P1Y2M10DT2H30M/2008-05-11T15:30:00Z",
                interval="P2DT12H",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_radar_profiler_info(
            station_id, time=time, interval=interval, request_options=request_options
        )
        return _response.data
