

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..types.date import Date
from ..types.gridpoint_forecast_geo_json import GridpointForecastGeoJson
from ..types.gridpoint_forecast_units import GridpointForecastUnits
from ..types.gridpoint_geo_json import GridpointGeoJson
from ..types.nws_forecast_office_id import NwsForecastOfficeId
from ..types.nws_zone_id import NwsZoneId
from ..types.problem_detail import ProblemDetail
from ..types.time import Time
from ..types.zone_forecast_geo_json import ZoneForecastGeoJson
from .types.get_forecast_request_feature_flags_item import GetForecastRequestFeatureFlagsItem
from .types.get_hourly_forecast_request_feature_flags_item import GetHourlyForecastRequestFeatureFlagsItem
from pydantic import ValidationError


class RawForecastsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_forecast_raw(
        self, wfo: NwsForecastOfficeId, gridpoint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GridpointGeoJson]:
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
        HttpResponse[GridpointGeoJson]
            Gridpoint forecast data
        """
        _response = self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GridpointGeoJson,
                    parse_obj_as(
                        type_=GridpointGeoJson,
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

    def get_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GridpointForecastGeoJson]:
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
        HttpResponse[GridpointForecastGeoJson]
            A forecast for a gridpoint.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}/forecast",
            method="GET",
            params={
                "units": units,
            },
            headers={
                "Feature-Flags": str(feature_flags) if feature_flags is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GridpointForecastGeoJson,
                    parse_obj_as(
                        type_=GridpointForecastGeoJson,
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

    def get_hourly_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetHourlyForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GridpointForecastGeoJson]:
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
        HttpResponse[GridpointForecastGeoJson]
            A forecast for a gridpoint.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}/forecast/hourly",
            method="GET",
            params={
                "units": units,
            },
            headers={
                "Feature-Flags": str(feature_flags) if feature_flags is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GridpointForecastGeoJson,
                    parse_obj_as(
                        type_=GridpointForecastGeoJson,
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

    def get_tafs(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/tafs",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def get_taf(
        self, station_id: str, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/tafs/{encode_path_param(date)}/{encode_path_param(time)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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

    def get_zone_forecast(
        self, type: str, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ZoneForecastGeoJson]:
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
        HttpResponse[ZoneForecastGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"zones/{encode_path_param(type)}/{encode_path_param(zone_id)}/forecast",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneForecastGeoJson,
                    parse_obj_as(
                        type_=ZoneForecastGeoJson,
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


class AsyncRawForecastsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_forecast_raw(
        self, wfo: NwsForecastOfficeId, gridpoint: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GridpointGeoJson]:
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
        AsyncHttpResponse[GridpointGeoJson]
            Gridpoint forecast data
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GridpointGeoJson,
                    parse_obj_as(
                        type_=GridpointGeoJson,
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

    async def get_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GridpointForecastGeoJson]:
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
        AsyncHttpResponse[GridpointForecastGeoJson]
            A forecast for a gridpoint.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}/forecast",
            method="GET",
            params={
                "units": units,
            },
            headers={
                "Feature-Flags": str(feature_flags) if feature_flags is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GridpointForecastGeoJson,
                    parse_obj_as(
                        type_=GridpointForecastGeoJson,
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

    async def get_hourly_forecast(
        self,
        wfo: NwsForecastOfficeId,
        gridpoint: str,
        *,
        units: typing.Optional[GridpointForecastUnits] = None,
        feature_flags: typing.Optional[typing.Sequence[GetHourlyForecastRequestFeatureFlagsItem]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GridpointForecastGeoJson]:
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
        AsyncHttpResponse[GridpointForecastGeoJson]
            A forecast for a gridpoint.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"gridpoints/{encode_path_param(wfo)}/{encode_path_param(gridpoint)}/forecast/hourly",
            method="GET",
            params={
                "units": units,
            },
            headers={
                "Feature-Flags": str(feature_flags) if feature_flags is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GridpointForecastGeoJson,
                    parse_obj_as(
                        type_=GridpointForecastGeoJson,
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

    async def get_tafs(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        station_id : str
            Observation station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/tafs",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def get_taf(
        self, station_id: str, date: Date, time: Time, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/tafs/{encode_path_param(date)}/{encode_path_param(time)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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

    async def get_zone_forecast(
        self, type: str, zone_id: NwsZoneId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ZoneForecastGeoJson]:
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
        AsyncHttpResponse[ZoneForecastGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"zones/{encode_path_param(type)}/{encode_path_param(zone_id)}/forecast",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ZoneForecastGeoJson,
                    parse_obj_as(
                        type_=ZoneForecastGeoJson,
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
