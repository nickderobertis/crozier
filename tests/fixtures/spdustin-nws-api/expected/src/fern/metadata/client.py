

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.area_code import AreaCode
from ..types.nws_office_id import NwsOfficeId
from ..types.nws_zone_id import NwsZoneId
from ..types.nws_zone_type import NwsZoneType
from ..types.observation_station_collection_geo_json import ObservationStationCollectionGeoJson
from ..types.observation_station_geo_json import ObservationStationGeoJson
from ..types.office import Office
from ..types.point_geo_json import PointGeoJson
from ..types.point_string import PointString
from ..types.zone_geo_json import ZoneGeoJson
from .raw_client import AsyncRawMetadataClient, RawMetadataClient


class MetadataClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetadataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetadataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetadataClient
        """
        return self._raw_client

    def get_observation_stations(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        state: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationStationCollectionGeoJson:
        """
        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by observation station ID

        state : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            Filter by state/marine area code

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
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.metadata.get_observation_stations()
        """
        _response = self._raw_client.get_observation_stations(
            id=id, state=state, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    def get_observation_station_info(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ObservationStationGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationStationGeoJson
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.metadata.get_observation_station_info(
            station_id="KORD",
        )
        """
        _response = self._raw_client.get_observation_station_info(station_id, request_options=request_options)
        return _response.data

    def get_office_info(
        self, office_id: NwsOfficeId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Office:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            success

        Examples
        --------
        from fern import FernApi, NwsOfficeId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.metadata.get_office_info(
            office_id=NwsOfficeId.ARH,
        )
        """
        _response = self._raw_client.get_office_info(office_id, request_options=request_options)
        return _response.data

    def get_lat_long_info(
        self, point: PointString, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PointGeoJson:
        """
        Parameters
        ----------
        point : PointString
            Point (latitude, longitude)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PointGeoJson
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.metadata.get_lat_long_info(
            point="point",
        )
        """
        _response = self._raw_client.get_lat_long_info(point, request_options=request_options)
        return _response.data

    def get_zone_info(
        self,
        type: NwsZoneType,
        zone_id: NwsZoneId,
        *,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZoneGeoJson:
        """
        Parameters
        ----------
        type : NwsZoneType
            Zone type

        zone_id : NwsZoneId
            NWS public zone/county identifier

        effective : typing.Optional[dt.datetime]
            Effective date/time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneGeoJson
            success

        Examples
        --------
        from fern import FernApi, NwsZoneType

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.metadata.get_zone_info(
            type=NwsZoneType.LAND,
            zone_id="zoneId",
        )
        """
        _response = self._raw_client.get_zone_info(type, zone_id, effective=effective, request_options=request_options)
        return _response.data

    def get_zone_stations(
        self,
        zone_id: NwsZoneId,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationStationCollectionGeoJson:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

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
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.metadata.get_zone_stations(
            zone_id="zoneId",
        )
        """
        _response = self._raw_client.get_zone_stations(
            zone_id, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data


class AsyncMetadataClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetadataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetadataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetadataClient
        """
        return self._raw_client

    async def get_observation_stations(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        state: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationStationCollectionGeoJson:
        """
        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by observation station ID

        state : typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]]
            Filter by state/marine area code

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

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.metadata.get_observation_stations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_observation_stations(
            id=id, state=state, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def get_observation_station_info(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ObservationStationGeoJson:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ObservationStationGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.metadata.get_observation_station_info(
                station_id="KORD",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_observation_station_info(station_id, request_options=request_options)
        return _response.data

    async def get_office_info(
        self, office_id: NwsOfficeId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Office:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsOfficeId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.metadata.get_office_info(
                office_id=NwsOfficeId.ARH,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_office_info(office_id, request_options=request_options)
        return _response.data

    async def get_lat_long_info(
        self, point: PointString, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PointGeoJson:
        """
        Parameters
        ----------
        point : PointString
            Point (latitude, longitude)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PointGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.metadata.get_lat_long_info(
                point="point",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_lat_long_info(point, request_options=request_options)
        return _response.data

    async def get_zone_info(
        self,
        type: NwsZoneType,
        zone_id: NwsZoneId,
        *,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ZoneGeoJson:
        """
        Parameters
        ----------
        type : NwsZoneType
            Zone type

        zone_id : NwsZoneId
            NWS public zone/county identifier

        effective : typing.Optional[dt.datetime]
            Effective date/time

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ZoneGeoJson
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsZoneType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.metadata.get_zone_info(
                type=NwsZoneType.LAND,
                zone_id="zoneId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_zone_info(
            type, zone_id, effective=effective, request_options=request_options
        )
        return _response.data

    async def get_zone_stations(
        self,
        zone_id: NwsZoneId,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ObservationStationCollectionGeoJson:
        """
        Parameters
        ----------
        zone_id : NwsZoneId
            NWS public zone/county identifier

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

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.metadata.get_zone_stations(
                zone_id="zoneId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_zone_stations(
            zone_id, limit=limit, cursor=cursor, request_options=request_options
        )
        return _response.data
