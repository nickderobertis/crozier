

import datetime as dt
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
from ..types.nws_zone_id import NwsZoneId
from ..types.observation_collection_geo_json import ObservationCollectionGeoJson
from ..types.observation_geo_json import ObservationGeoJson
from ..types.problem_detail import ProblemDetail
from ..types.time import Time
from pydantic import ValidationError


class RawConditionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_observations(
        self,
        station_id: str,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ObservationCollectionGeoJson]:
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
        HttpResponse[ObservationCollectionGeoJson]
            A collection of observation records.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/observations",
            method="GET",
            params={
                "start": start,
                "end": end,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationCollectionGeoJson,
                    parse_obj_as(
                        type_=ObservationCollectionGeoJson,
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

    def get_latest_observation(
        self,
        station_id: str,
        *,
        require_qc: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ObservationGeoJson]:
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
        HttpResponse[ObservationGeoJson]
            An observation record.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/observations/latest",
            method="GET",
            params={
                "require_qc": require_qc,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationGeoJson,
                    parse_obj_as(
                        type_=ObservationGeoJson,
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

    def get_observation(
        self, station_id: str, timestamp: dt.datetime, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ObservationGeoJson]:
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
        HttpResponse[ObservationGeoJson]
            An observation record.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/observations/{encode_path_param(timestamp)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationGeoJson,
                    parse_obj_as(
                        type_=ObservationGeoJson,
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

    def get_zone_observations(
        self,
        zone_id: NwsZoneId,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ObservationCollectionGeoJson]:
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
        HttpResponse[ObservationCollectionGeoJson]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"zones/forecast/{encode_path_param(zone_id)}/observations",
            method="GET",
            params={
                "start": start,
                "end": end,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationCollectionGeoJson,
                    parse_obj_as(
                        type_=ObservationCollectionGeoJson,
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


class AsyncRawConditionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_observations(
        self,
        station_id: str,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ObservationCollectionGeoJson]:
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
        AsyncHttpResponse[ObservationCollectionGeoJson]
            A collection of observation records.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/observations",
            method="GET",
            params={
                "start": start,
                "end": end,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationCollectionGeoJson,
                    parse_obj_as(
                        type_=ObservationCollectionGeoJson,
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

    async def get_latest_observation(
        self,
        station_id: str,
        *,
        require_qc: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ObservationGeoJson]:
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
        AsyncHttpResponse[ObservationGeoJson]
            An observation record.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/observations/latest",
            method="GET",
            params={
                "require_qc": require_qc,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationGeoJson,
                    parse_obj_as(
                        type_=ObservationGeoJson,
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

    async def get_observation(
        self, station_id: str, timestamp: dt.datetime, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ObservationGeoJson]:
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
        AsyncHttpResponse[ObservationGeoJson]
            An observation record.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"stations/{encode_path_param(station_id)}/observations/{encode_path_param(timestamp)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationGeoJson,
                    parse_obj_as(
                        type_=ObservationGeoJson,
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

    async def get_zone_observations(
        self,
        zone_id: NwsZoneId,
        *,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ObservationCollectionGeoJson]:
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
        AsyncHttpResponse[ObservationCollectionGeoJson]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"zones/forecast/{encode_path_param(zone_id)}/observations",
            method="GET",
            params={
                "start": start,
                "end": end,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ObservationCollectionGeoJson,
                    parse_obj_as(
                        type_=ObservationCollectionGeoJson,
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
