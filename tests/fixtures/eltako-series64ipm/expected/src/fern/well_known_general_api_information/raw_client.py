

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.well_known import WellKnown
from pydantic import ValidationError


class RawWellKnownGeneralApiInformationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def well_known_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[WellKnown]:
        """
        The `.well-known` endpoint provides information about the device.

        Following the well-known URI guidelines according to RFC 5785, it is always accessible under the identical path {baseUrl}/.well-known/eltako/devices, regardless of the REST API version.

        This request does not require any authorization as it is supposed to be public and reachable without having to know anything about the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WellKnown]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            ".well-known/eltako/devices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WellKnown,
                    parse_obj_as(
                        type_=WellKnown,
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


class AsyncRawWellKnownGeneralApiInformationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def well_known_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WellKnown]:
        """
        The `.well-known` endpoint provides information about the device.

        Following the well-known URI guidelines according to RFC 5785, it is always accessible under the identical path {baseUrl}/.well-known/eltako/devices, regardless of the REST API version.

        This request does not require any authorization as it is supposed to be public and reachable without having to know anything about the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WellKnown]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            ".well-known/eltako/devices",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WellKnown,
                    parse_obj_as(
                        type_=WellKnown,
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
