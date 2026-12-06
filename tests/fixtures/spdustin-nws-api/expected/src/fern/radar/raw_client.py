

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
from ..types.iso8601duration import Iso8601Duration
from ..types.iso8601interval_two import Iso8601IntervalTwo
from ..types.problem_detail import ProblemDetail
from pydantic import ValidationError


class RawRadarClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_radar_servers(
        self, *, reporting_host: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            "radar/servers",
            method="GET",
            params={
                "reportingHost": reporting_host,
            },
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

    def get_radar_server(
        self,
        id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"radar/servers/{encode_path_param(id)}",
            method="GET",
            params={
                "reportingHost": reporting_host,
            },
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

    def get_radar_stations(
        self,
        *,
        station_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            "radar/stations",
            method="GET",
            params={
                "stationType": ",".join(map(str, station_type))
                if isinstance(station_type, (list, tuple, set))
                else station_type,
                "reportingHost": reporting_host,
                "host": host,
            },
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

    def get_radar_station_info(
        self,
        station_id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"radar/stations/{encode_path_param(station_id)}",
            method="GET",
            params={
                "reportingHost": reporting_host,
                "host": host,
            },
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

    def get_radar_station_alarms(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Parameters
        ----------
        station_id : str
            Radar station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"radar/stations/{encode_path_param(station_id)}/alarms",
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
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"radar/queues/{encode_path_param(host)}",
            method="GET",
            params={
                "limit": limit,
                "arrived": arrived,
                "created": created,
                "published": published,
                "station": station,
                "type": type,
                "feed": feed,
                "resolution": resolution,
            },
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

    def get_radar_profiler_info(
        self,
        station_id: str,
        *,
        time: typing.Optional[Iso8601IntervalTwo] = None,
        interval: typing.Optional[Iso8601Duration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Any]:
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
        HttpResponse[typing.Any]
            success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"radar/profilers/{encode_path_param(station_id)}",
            method="GET",
            params={
                "time": time,
                "interval": interval,
            },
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


class AsyncRawRadarClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_radar_servers(
        self, *, reporting_host: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        reporting_host : typing.Optional[str]
            Show records from specific reporting host

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "radar/servers",
            method="GET",
            params={
                "reportingHost": reporting_host,
            },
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

    async def get_radar_server(
        self,
        id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"radar/servers/{encode_path_param(id)}",
            method="GET",
            params={
                "reportingHost": reporting_host,
            },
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

    async def get_radar_stations(
        self,
        *,
        station_type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "radar/stations",
            method="GET",
            params={
                "stationType": ",".join(map(str, station_type))
                if isinstance(station_type, (list, tuple, set))
                else station_type,
                "reportingHost": reporting_host,
                "host": host,
            },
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

    async def get_radar_station_info(
        self,
        station_id: str,
        *,
        reporting_host: typing.Optional[str] = None,
        host: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"radar/stations/{encode_path_param(station_id)}",
            method="GET",
            params={
                "reportingHost": reporting_host,
                "host": host,
            },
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

    async def get_radar_station_alarms(
        self, station_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Parameters
        ----------
        station_id : str
            Radar station ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"radar/stations/{encode_path_param(station_id)}/alarms",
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
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"radar/queues/{encode_path_param(host)}",
            method="GET",
            params={
                "limit": limit,
                "arrived": arrived,
                "created": created,
                "published": published,
                "station": station,
                "type": type,
                "feed": feed,
                "resolution": resolution,
            },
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

    async def get_radar_profiler_info(
        self,
        station_id: str,
        *,
        time: typing.Optional[Iso8601IntervalTwo] = None,
        interval: typing.Optional[Iso8601Duration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Any]:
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
        AsyncHttpResponse[typing.Any]
            success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"radar/profilers/{encode_path_param(station_id)}",
            method="GET",
            params={
                "time": time,
                "interval": interval,
            },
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
