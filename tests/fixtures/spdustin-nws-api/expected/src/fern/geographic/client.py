

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.area_code import AreaCode
from ..types.center_weather_service_unit_json_ld import CenterWeatherServiceUnitJsonLd
from ..types.nws_center_weather_service_unit_id import NwsCenterWeatherServiceUnitId
from ..types.nws_forecast_office_id import NwsForecastOfficeId
from ..types.nws_zone_id import NwsZoneId
from ..types.nws_zone_type import NwsZoneType
from ..types.observation_station_collection_geo_json import ObservationStationCollectionGeoJson
from ..types.point_string import PointString
from ..types.region_code import RegionCode
from ..types.zone_collection_geo_json import ZoneCollectionGeoJson
from .raw_client import AsyncRawGeographicClient, RawGeographicClient


class GeographicClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGeographicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGeographicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGeographicClient
        """
        return self._raw_client

    def get_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CenterWeatherServiceUnitJsonLd:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CenterWeatherServiceUnitJsonLd
            success

        Examples
        --------
        from fern import FernApi, NwsCenterWeatherServiceUnitId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.geographic.get_cwsu(
            cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
        )
        """
        _response = self._raw_client.get_cwsu(cwsu_id, request_options=request_options)
        return _response.data

    def get_gridpoint_observation_stations(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationStationCollectionGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        limit : typing.Optional[int]
            Limit

        cursor : typing.Optional[str]
            Pagination cursor

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationStationCollectionGeoJson
            A collection of observation stations.

        Examples
        --------
        from fern import FernApi, NwsForecastOfficeId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.geographic.get_gridpoint_observation_stations(
            wfo=NwsForecastOfficeId.AKQ,
            gridpoint="gridpoint",
        )
        """
        _response = self._raw_client.get_gridpoint_observation_stations(
            wfo, gridpoint, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    def get_zones(
        self,
        *,
        id: typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]] = None,
        area: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        region: typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]] = None,
        type: typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]] = None,
        point: typing.Optional[PointString] = None,
        include_geometry: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZoneCollectionGeoJson:
        """
        Parameters
        ----------
        id : typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]
            Zone ID (forecast or county)

        area : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            State/marine area code

        region : typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]]
            Region code

        type : typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]]
            Zone type

        point : typing.Optional[PointString]
            Point (latitude,longitude)

        include_geometry : typing.Optional[bool]
            Include geometry in results (true/false)

        limit : typing.Optional[int]
            Limit

        effective : typing.Optional[dt.datetime]
            Effective date/time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneCollectionGeoJson
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.geographic.get_zones()
        """
        _response = self._raw_client.get_zones(
            id=id,
            area=area,
            region=region,
            type=type,
            point=point,
            include_geometry=include_geometry,
            limit=limit,
            effective=effective,
            request_options=request_options,
        )
        return _response.data

    def get_zones_by_type(
        self,
        type_path_param: NwsZoneType,
        *,
        id: typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]] = None,
        area: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        region: typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]] = None,
        type: typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]] = None,
        point: typing.Optional[PointString] = None,
        include_geometry: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZoneCollectionGeoJson:
        """
        Parameters
        ----------
        type_path_param : NwsZoneType
            Zone type

        id : typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]
            Zone ID (forecast or county)

        area : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            State/marine area code

        region : typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]]
            Region code

        type : typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]]
            Zone type

        point : typing.Optional[PointString]
            Point (latitude,longitude)

        include_geometry : typing.Optional[bool]
            Include geometry in results (true/false)

        limit : typing.Optional[int]
            Limit

        effective : typing.Optional[dt.datetime]
            Effective date/time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneCollectionGeoJson
            success

        Examples
        --------
        from fern import FernApi, NwsZoneType

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.geographic.get_zones_by_type(
            type_path_param=NwsZoneType.LAND,
        )
        """
        _response = self._raw_client.get_zones_by_type(
            type_path_param,
            id=id,
            area=area,
            region=region,
            type=type,
            point=point,
            include_geometry=include_geometry,
            limit=limit,
            effective=effective,
            request_options=request_options,
        )
        return _response.data


class AsyncGeographicClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGeographicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGeographicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGeographicClient
        """
        return self._raw_client

    async def get_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CenterWeatherServiceUnitJsonLd:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CenterWeatherServiceUnitJsonLd
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsCenterWeatherServiceUnitId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.geographic.get_cwsu(
                cwsu_id=NwsCenterWeatherServiceUnitId.ZAB,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cwsu(cwsu_id, request_options=request_options)
        return _response.data

    async def get_gridpoint_observation_stations(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationStationCollectionGeoJson:
        """
        Parameters
        ----------
        wfo : NwsForecastOfficeId
            Forecast office ID

        gridpoint : str
            Forecast gridpoint pair(see https://weather-gov.github.io/api/gridpoints for more info)

        limit : typing.Optional[int]
            Limit

        cursor : typing.Optional[str]
            Pagination cursor

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationStationCollectionGeoJson
            A collection of observation stations.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsForecastOfficeId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.geographic.get_gridpoint_observation_stations(
                wfo=NwsForecastOfficeId.AKQ,
                gridpoint="gridpoint",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_gridpoint_observation_stations(
            wfo, gridpoint, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def get_zones(
        self,
        *,
        id: typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]] = None,
        area: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        region: typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]] = None,
        type: typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]] = None,
        point: typing.Optional[PointString] = None,
        include_geometry: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZoneCollectionGeoJson:
        """
        Parameters
        ----------
        id : typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]
            Zone ID (forecast or county)

        area : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            State/marine area code

        region : typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]]
            Region code

        type : typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]]
            Zone type

        point : typing.Optional[PointString]
            Point (latitude,longitude)

        include_geometry : typing.Optional[bool]
            Include geometry in results (true/false)

        limit : typing.Optional[int]
            Limit

        effective : typing.Optional[dt.datetime]
            Effective date/time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneCollectionGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.geographic.get_zones()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_zones(
            id=id,
            area=area,
            region=region,
            type=type,
            point=point,
            include_geometry=include_geometry,
            limit=limit,
            effective=effective,
            request_options=request_options,
        )
        return _response.data

    async def get_zones_by_type(
        self,
        type_path_param: NwsZoneType,
        *,
        id: typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]] = None,
        area: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        region: typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]] = None,
        type: typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]] = None,
        point: typing.Optional[PointString] = None,
        include_geometry: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZoneCollectionGeoJson:
        """
        Parameters
        ----------
        type_path_param : NwsZoneType
            Zone type

        id : typing.Optional[typing.Union[NwsZoneId, typing.Sequence[NwsZoneId]]]
            Zone ID (forecast or county)

        area : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            State/marine area code

        region : typing.Optional[typing.Union[RegionCode, typing.Sequence[RegionCode]]]
            Region code

        type : typing.Optional[typing.Union[NwsZoneType, typing.Sequence[NwsZoneType]]]
            Zone type

        point : typing.Optional[PointString]
            Point (latitude,longitude)

        include_geometry : typing.Optional[bool]
            Include geometry in results (true/false)

        limit : typing.Optional[int]
            Limit

        effective : typing.Optional[dt.datetime]
            Effective date/time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneCollectionGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsZoneType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.geographic.get_zones_by_type(
                type_path_param=NwsZoneType.LAND,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_zones_by_type(
            type_path_param,
            id=id,
            area=area,
            region=region,
            type=type,
            point=point,
            include_geometry=include_geometry,
            limit=limit,
            effective=effective,
            request_options=request_options,
        )
        return _response.data
