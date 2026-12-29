

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.serverinfo_v1total_online_response import ServerinfoV1TotalOnlineResponse
from ..types.serverinfo_v1world_time_response import ServerinfoV1WorldTimeResponse
from pydantic import ValidationError


class RawServerinfoserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def totalonline(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServerinfoV1TotalOnlineResponse]:
        """
        Get the current and maximum player online counts.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerinfoV1TotalOnlineResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/serverinfo/totalonline",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerinfoV1TotalOnlineResponse,
                    parse_obj_as(
                        type_=ServerinfoV1TotalOnlineResponse,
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

    def worldtime(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ServerinfoV1WorldTimeResponse]:
        """
        Get the current in-game world time.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ServerinfoV1WorldTimeResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/serverinfo/worldtime",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerinfoV1WorldTimeResponse,
                    parse_obj_as(
                        type_=ServerinfoV1WorldTimeResponse,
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


class AsyncRawServerinfoserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def totalonline(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServerinfoV1TotalOnlineResponse]:
        """
        Get the current and maximum player online counts.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerinfoV1TotalOnlineResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/serverinfo/totalonline",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerinfoV1TotalOnlineResponse,
                    parse_obj_as(
                        type_=ServerinfoV1TotalOnlineResponse,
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

    async def worldtime(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ServerinfoV1WorldTimeResponse]:
        """
        Get the current in-game world time.

         Errors:
           - INTERNAL (500): database failure

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ServerinfoV1WorldTimeResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/serverinfo/worldtime",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ServerinfoV1WorldTimeResponse,
                    parse_obj_as(
                        type_=ServerinfoV1WorldTimeResponse,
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
