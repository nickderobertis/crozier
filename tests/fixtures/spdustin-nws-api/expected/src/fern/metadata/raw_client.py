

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
from ..types.nws_office_id import NwsOfficeId
from ..types.nws_zone_id import NwsZoneId
from ..types.nws_zone_type import NwsZoneType
from ..types.observation_station_collection_geo_json import ObservationStationCollectionGeoJson
from ..types.observation_station_geo_json import ObservationStationGeoJson
from ..types.office import Office
from ..types.point_geo_json import PointGeoJson
from ..types.point_string import PointString
from ..types.problem_detail import ProblemDetail
from ..types.zone_geo_json import ZoneGeoJson
from pydantic import ValidationError


class RawMetadataClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_observation_stations(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        state: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ObservationStationCollectionGeoJson]:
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
        HttpResponse[ObservationStationCollectionGeoJson]
            A collection of observation stations.
        """
        _response = self._client_wrapper.httpx_client.request(
            "stations",
            method="GET",
            params={
                "id": ",".join(map(str, id)) if isinstance(id, (list, tuple, set)) else id,
                "state": ",".join(map(str, state)) if isinstance(state, (list, tuple, set)) else state,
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

    def get_observation_station_info(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ObservationStationGeoJson]:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ObservationStationGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationStationGeoJson,
                    parse_obj_as(
                        type_=ObservationStationGeoJson,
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

    def get_office_info(
        self, office_id: NwsOfficeId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Office]:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Office]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"offices/{encode_path_param(office_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Office,
                    parse_obj_as(
                        type_=Office,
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

    def get_lat_long_info(
        self, point: PointString, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PointGeoJson]:
        """
        Parameters
        ----------
        point : PointString
            Point (latitude, longitude)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PointGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"points/{encode_path_param(point)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointGeoJson,
                    parse_obj_as(
                        type_=PointGeoJson,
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

    def get_zone_info(
        self,
        type: NwsZoneType,
        zone_id: NwsZoneId,
        *,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ZoneGeoJson]:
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
        HttpResponse[ZoneGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"zones/{encode_path_param(type)}/{encode_path_param(zone_id)}",
            method="GET",
            params={
                "effective": serialize_datetime(effective) if effective is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneGeoJson,
                    parse_obj_as(
                        type_=ZoneGeoJson,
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

    def get_zone_stations(
        self,
        zone_id: NwsZoneId,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ObservationStationCollectionGeoJson]:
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
        HttpResponse[ObservationStationCollectionGeoJson]
            A collection of observation stations.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"zones/forecast/{encode_path_param(zone_id)}/stations",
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


class AsyncRawMetadataClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_observation_stations(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        state: typing.Optional[typing.Union[AreaCode, typing.Sequence[AreaCode]]] = None,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ObservationStationCollectionGeoJson]:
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
        AsyncHttpResponse[ObservationStationCollectionGeoJson]
            A collection of observation stations.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "stations",
            method="GET",
            params={
                "id": ",".join(map(str, id)) if isinstance(id, (list, tuple, set)) else id,
                "state": ",".join(map(str, state)) if isinstance(state, (list, tuple, set)) else state,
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

    async def get_observation_station_info(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ObservationStationGeoJson]:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ObservationStationGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationStationGeoJson,
                    parse_obj_as(
                        type_=ObservationStationGeoJson,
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

    async def get_office_info(
        self, office_id: NwsOfficeId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Office]:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Office]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"offices/{encode_path_param(office_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Office,
                    parse_obj_as(
                        type_=Office,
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

    async def get_lat_long_info(
        self, point: PointString, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PointGeoJson]:
        """
        Parameters
        ----------
        point : PointString
            Point (latitude, longitude)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PointGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"points/{encode_path_param(point)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PointGeoJson,
                    parse_obj_as(
                        type_=PointGeoJson,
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

    async def get_zone_info(
        self,
        type: NwsZoneType,
        zone_id: NwsZoneId,
        *,
        effective: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ZoneGeoJson]:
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
        AsyncHttpResponse[ZoneGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"zones/{encode_path_param(type)}/{encode_path_param(zone_id)}",
            method="GET",
            params={
                "effective": serialize_datetime(effective) if effective is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneGeoJson,
                    parse_obj_as(
                        type_=ZoneGeoJson,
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

    async def get_zone_stations(
        self,
        zone_id: NwsZoneId,
        *,
        limit: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ObservationStationCollectionGeoJson]:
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
        AsyncHttpResponse[ObservationStationCollectionGeoJson]
            A collection of observation stations.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"zones/forecast/{encode_path_param(zone_id)}/stations",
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
