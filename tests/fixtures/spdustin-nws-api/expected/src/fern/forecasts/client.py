

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.date import Date
from ..types.gridpoint_forecast_geo_json import GridpointForecastGeoJson
from ..types.gridpoint_forecast_units import GridpointForecastUnits
from ..types.gridpoint_geo_json import GridpointGeoJson
from ..types.nws_forecast_office_id import NwsForecastOfficeId
from ..types.nws_zone_id import NwsZoneId
from ..types.time import Time
from ..types.zone_forecast_geo_json import ZoneForecastGeoJson
from .raw_client import AsyncRawForecastsClient, RawForecastsClient
from .types.get_forecast_request_feature_flags_item import GetForecastRequestFeatureFlagsItem
from .types.get_hourly_forecast_request_feature_flags_item import GetHourlyForecastRequestFeatureFlagsItem


class ForecastsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawForecastsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawForecastsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawForecastsClient
        """
        return self._raw_client

    def get_forecast_raw(
        self, wfo: NwsForecastOfficeId, gridpoint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GridpointGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GridpointGeoJson
            Gridpoint forecast data

        Examples
        --------
        from fern import FernApi, NwsForecastOfficeId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.forecasts.get_forecast_raw(
            wfo=NwsForecastOfficeId.AKQ,
            gridpoint="gridpoint",
        )
        """
        _response = self._raw_client.get_forecast_raw(wfo, gridpoint, request_options=request_options)
        return _response.data

    def get_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GridpointForecastGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        units : typing.Optional[GridpointForecastUnits]
            Use US customary or SI (metric) units in textual output

        feature_flags : typing.Optional[typing.Sequence[GetForecastRequestFeatureFlagsItem]]
            Enable future and experimental features (see documentation for more info): * forecast_temperature_qv: Represent temperature as QuantitativeValue * forecast_wind_speed_qv: Represent wind speed as QuantitativeValue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GridpointForecastGeoJson
            A forecast for a gridpoint.

        Examples
        --------
        from fern import FernApi, NwsForecastOfficeId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.forecasts.get_forecast(
            wfo=NwsForecastOfficeId.AKQ,
            gridpoint="gridpoint",
        )
        """
        _response = self._raw_client.get_forecast(
            wfo, gridpoint, units=units, feature_flags=feature_flags, request_options=request_options
        )
        return _response.data

    def get_hourly_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetHourlyForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GridpointForecastGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        units : typing.Optional[GridpointForecastUnits]
            Use US customary or SI (metric) units in textual output

        feature_flags : typing.Optional[typing.Sequence[GetHourlyForecastRequestFeatureFlagsItem]]
            Enable future and experimental features (see documentation for more info): * forecast_temperature_qv: Represent temperature as QuantitativeValue * forecast_wind_speed_qv: Represent wind speed as QuantitativeValue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GridpointForecastGeoJson
            A forecast for a gridpoint.

        Examples
        --------
        from fern import FernApi, NwsForecastOfficeId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.forecasts.get_hourly_forecast(
            wfo=NwsForecastOfficeId.AKQ,
            gridpoint="gridpoint",
        )
        """
        _response = self._raw_client.get_hourly_forecast(
            wfo, gridpoint, units=units, feature_flags=feature_flags, request_options=request_options
        )
        return _response.data

    def get_tafs(self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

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
        client.forecasts.get_tafs(
            station_id="KORD",
        )
        """
        _response = self._raw_client.get_tafs(station_id, request_options=request_options)
        return _response.data

    def get_taf(
        self, station_id: str, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        date : Date
            Date (YYYY-MM-DD format)

        time : Time
            Time (HHMM format). This time is always specified in UTC (Zulu) time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.forecasts.get_taf(
            station_id="KORD",
            date=datetime.date.fromisoformat(
                "2025-02-23",
            ),
            time="0419",
        )
        """
        _response = self._raw_client.get_taf(station_id, date, time, request_options=request_options)
        return _response.data

    def get_zone_forecast(
        self, type: str, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ZoneForecastGeoJson:
        """
        Parameters
        ----------
        type : str
            Zone type

        zone_id : NwsZoneId
            NWS public zone/county identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneForecastGeoJson
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.forecasts.get_zone_forecast(
            type="type",
            zone_id="zoneId",
        )
        """
        _response = self._raw_client.get_zone_forecast(type, zone_id, request_options=request_options)
        return _response.data


class AsyncForecastsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawForecastsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawForecastsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawForecastsClient
        """
        return self._raw_client

    async def get_forecast_raw(
        self, wfo: NwsForecastOfficeId, gridpoint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GridpointGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GridpointGeoJson
            Gridpoint forecast data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsForecastOfficeId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.forecasts.get_forecast_raw(
                wfo=NwsForecastOfficeId.AKQ,
                gridpoint="gridpoint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_forecast_raw(wfo, gridpoint, request_options=request_options)
        return _response.data

    async def get_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GridpointForecastGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        units : typing.Optional[GridpointForecastUnits]
            Use US customary or SI (metric) units in textual output

        feature_flags : typing.Optional[typing.Sequence[GetForecastRequestFeatureFlagsItem]]
            Enable future and experimental features (see documentation for more info): * forecast_temperature_qv: Represent temperature as QuantitativeValue * forecast_wind_speed_qv: Represent wind speed as QuantitativeValue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GridpointForecastGeoJson
            A forecast for a gridpoint.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsForecastOfficeId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.forecasts.get_forecast(
                wfo=NwsForecastOfficeId.AKQ,
                gridpoint="gridpoint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_forecast(
            wfo, gridpoint, units=units, feature_flags=feature_flags, request_options=request_options
        )
        return _response.data

    async def get_hourly_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetHourlyForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GridpointForecastGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        units : typing.Optional[GridpointForecastUnits]
            Use US customary or SI (metric) units in textual output

        feature_flags : typing.Optional[typing.Sequence[GetHourlyForecastRequestFeatureFlagsItem]]
            Enable future and experimental features (see documentation for more info): * forecast_temperature_qv: Represent temperature as QuantitativeValue * forecast_wind_speed_qv: Represent wind speed as QuantitativeValue

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GridpointForecastGeoJson
            A forecast for a gridpoint.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsForecastOfficeId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.forecasts.get_hourly_forecast(
                wfo=NwsForecastOfficeId.AKQ,
                gridpoint="gridpoint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_hourly_forecast(
            wfo, gridpoint, units=units, feature_flags=feature_flags, request_options=request_options
        )
        return _response.data

    async def get_tafs(self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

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
            await client.forecasts.get_tafs(
                station_id="KORD",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tafs(station_id, request_options=request_options)
        return _response.data

    async def get_taf(
        self, station_id: str, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        date : Date
            Date (YYYY-MM-DD format)

        time : Time
            Time (HHMM format). This time is always specified in UTC (Zulu) time.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.forecasts.get_taf(
                station_id="KORD",
                date=datetime.date.fromisoformat(
                    "2025-02-23",
                ),
                time="0419",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_taf(station_id, date, time, request_options=request_options)
        return _response.data

    async def get_zone_forecast(
        self, type: str, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ZoneForecastGeoJson:
        """
        Parameters
        ----------
        type : str
            Zone type

        zone_id : NwsZoneId
            NWS public zone/county identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneForecastGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.forecasts.get_zone_forecast(
                type="type",
                zone_id="zoneId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_zone_forecast(type, zone_id, request_options=request_options)
        return _response.data
