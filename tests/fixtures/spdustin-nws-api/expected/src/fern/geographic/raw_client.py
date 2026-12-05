

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..types.area_code import AreaCode
from ..types.center_weather_service_unit_json_ld import CenterWeatherServiceUnitJsonLd
from ..types.nws_center_weather_service_unit_id import NwsCenterWeatherServiceUnitId
from ..types.nws_forecast_office_id import NwsForecastOfficeId
from ..types.nws_zone_id import NwsZoneId
from ..types.nws_zone_type import NwsZoneType
from ..types.observation_station_collection_geo_json import ObservationStationCollectionGeoJson
from ..types.point_string import PointString
from ..types.problem_detail import ProblemDetail
from ..types.region_code import RegionCode
from ..types.zone_collection_geo_json import ZoneCollectionGeoJson
from pydantic import ValidationError


class RawGeographicClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CenterWeatherServiceUnitJsonLd]:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CenterWeatherServiceUnitJsonLd]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"aviation/cwsus/{encode_path_param(cwsu_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CenterWeatherServiceUnitJsonLd,
                    parse_obj_as(
                        type_=CenterWeatherServiceUnitJsonLd,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_gridpoint_observation_stations(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ObservationStationCollectionGeoJson]:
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
        HttpResponse[ObservationStationCollectionGeoJson]
            A collection of observation stations.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}/stations",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationStationCollectionGeoJson,
                    parse_obj_as(
                        type_=ObservationStationCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ZoneCollectionGeoJson]:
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
        HttpResponse[ZoneCollectionGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            "zones",
            method="GET",
            params={
                "id": ",".join(map(str, id)) if isinstance(id, (list, tuple, set)) else id,
                "area": ",".join(map(str, area)) if isinstance(area, (list, tuple, set)) else area,
                "region": ",".join(map(str, region)) if isinstance(region, (list, tuple, set)) else region,
                "type": ",".join(map(str, type)) if isinstance(type, (list, tuple, set)) else type,
                "point": point,
                "include_geometry": include_geometry,
                "limit": limit,
                "effective": serialize_datetime(effective) if effective is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneCollectionGeoJson,
                    parse_obj_as(
                        type_=ZoneCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ZoneCollectionGeoJson]:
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
        HttpResponse[ZoneCollectionGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"zones/{encode_path_param(type_path_param)}",
            method="GET",
            params={
                "id": ",".join(map(str, id)) if isinstance(id, (list, tuple, set)) else id,
                "area": ",".join(map(str, area)) if isinstance(area, (list, tuple, set)) else area,
                "region": ",".join(map(str, region)) if isinstance(region, (list, tuple, set)) else region,
                "type": ",".join(map(str, type)) if isinstance(type, (list, tuple, set)) else type,
                "point": point,
                "include_geometry": include_geometry,
                "limit": limit,
                "effective": serialize_datetime(effective) if effective is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneCollectionGeoJson,
                    parse_obj_as(
                        type_=ZoneCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawGeographicClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_cwsu(
        self, cwsu_id: NwsCenterWeatherServiceUnitId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CenterWeatherServiceUnitJsonLd]:
        """
        Parameters
        ----------
        cwsu_id : NwsCenterWeatherServiceUnitId
            NWS CWSU ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CenterWeatherServiceUnitJsonLd]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"aviation/cwsus/{encode_path_param(cwsu_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CenterWeatherServiceUnitJsonLd,
                    parse_obj_as(
                        type_=CenterWeatherServiceUnitJsonLd,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_gridpoint_observation_stations(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ObservationStationCollectionGeoJson]:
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
        AsyncHttpResponse[ObservationStationCollectionGeoJson]
            A collection of observation stations.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}/stations",
            method="GET",
            params={
                "limit": limit,
                "cursor": cursor,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationStationCollectionGeoJson,
                    parse_obj_as(
                        type_=ObservationStationCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ZoneCollectionGeoJson]:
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
        AsyncHttpResponse[ZoneCollectionGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "zones",
            method="GET",
            params={
                "id": ",".join(map(str, id)) if isinstance(id, (list, tuple, set)) else id,
                "area": ",".join(map(str, area)) if isinstance(area, (list, tuple, set)) else area,
                "region": ",".join(map(str, region)) if isinstance(region, (list, tuple, set)) else region,
                "type": ",".join(map(str, type)) if isinstance(type, (list, tuple, set)) else type,
                "point": point,
                "include_geometry": include_geometry,
                "limit": limit,
                "effective": serialize_datetime(effective) if effective is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneCollectionGeoJson,
                    parse_obj_as(
                        type_=ZoneCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ZoneCollectionGeoJson]:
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
        AsyncHttpResponse[ZoneCollectionGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"zones/{encode_path_param(type_path_param)}",
            method="GET",
            params={
                "id": ",".join(map(str, id)) if isinstance(id, (list, tuple, set)) else id,
                "area": ",".join(map(str, area)) if isinstance(area, (list, tuple, set)) else area,
                "region": ",".join(map(str, region)) if isinstance(region, (list, tuple, set)) else region,
                "type": ",".join(map(str, type)) if isinstance(type, (list, tuple, set)) else type,
                "point": point,
                "include_geometry": include_geometry,
                "limit": limit,
                "effective": serialize_datetime(effective) if effective is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneCollectionGeoJson,
                    parse_obj_as(
                        type_=ZoneCollectionGeoJson,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ProblemDetail,
                        parse_obj_as(
                            type_=ProblemDetail,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
