

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..types.error_response import ErrorResponse
from ..types.health_liveness_response import HealthLivenessResponse
from ..types.health_ready_response import HealthReadyResponse
from pydantic import ValidationError


class RawHealthClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def check(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[HealthLivenessResponse]:
        """
        Lightweight liveness probe. Confirms the API process is up and responding.

        It deliberately touches **no** external dependency — no database query, no Redis command — so
        that frequent uptime polling does not keep database compute awake. It therefore cannot report
        on PostgreSQL or Redis, and never returns `503`. For dependency health use
        `GET /api/v1/health/ready`.

        This is the only truly public endpoint on the API: it requires no session, no API key, and no
        first-party origin.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HealthLivenessResponse]
            Server is healthy
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HealthLivenessResponse,
                    parse_obj_as(
                        type_=HealthLivenessResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ready(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[HealthReadyResponse]:
        """
        Deep readiness probe for deploy gates and manual diagnostics. Runs a `SELECT 1` against
        PostgreSQL and a `PING` against Redis, and returns `503` if either is unreachable.

        Because it wakes database compute on every call, prefer `GET /api/v1/health` for routine
        uptime monitoring. Like the liveness probe, it requires no authentication.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HealthReadyResponse]
            Database and Redis are both reachable
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/health/ready",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HealthReadyResponse,
                    parse_obj_as(
                        type_=HealthReadyResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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


class AsyncRawHealthClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def check(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HealthLivenessResponse]:
        """
        Lightweight liveness probe. Confirms the API process is up and responding.

        It deliberately touches **no** external dependency — no database query, no Redis command — so
        that frequent uptime polling does not keep database compute awake. It therefore cannot report
        on PostgreSQL or Redis, and never returns `503`. For dependency health use
        `GET /api/v1/health/ready`.

        This is the only truly public endpoint on the API: it requires no session, no API key, and no
        first-party origin.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HealthLivenessResponse]
            Server is healthy
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/health",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HealthLivenessResponse,
                    parse_obj_as(
                        type_=HealthLivenessResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ready(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HealthReadyResponse]:
        """
        Deep readiness probe for deploy gates and manual diagnostics. Runs a `SELECT 1` against
        PostgreSQL and a `PING` against Redis, and returns `503` if either is unreachable.

        Because it wakes database compute on every call, prefer `GET /api/v1/health` for routine
        uptime monitoring. Like the liveness probe, it requires no authentication.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HealthReadyResponse]
            Database and Redis are both reachable
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/health/ready",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HealthReadyResponse,
                    parse_obj_as(
                        type_=HealthReadyResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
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
