

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .types.mount import Mount
from .types.telescope import Telescope
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def register_telescope(
        self,
        *,
        name: str,
        aperture: float,
        mount: typing.Optional[Mount] = OMIT,
        retired: typing.Optional[str] = OMIT,
        reserved: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Telescope]:
        """
        Parameters
        ----------
        name : str

        aperture : float

        mount : typing.Optional[Mount]
            The mount, or null for a hand-held one.

        retired : typing.Optional[str]
            When it was retired.

        reserved : typing.Optional[typing.Any]
            Kept for later use.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Telescope]
            Registered
        """
        _response = self._client_wrapper.httpx_client.request(
            "telescopes",
            method="POST",
            json={
                "name": name,
                "aperture": aperture,
                "mount": convert_and_respect_annotation_metadata(
                    object_=mount, annotation=typing.Optional[Mount], direction="write"
                ),
                "retired": retired,
                "reserved": reserved,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Telescope,
                    parse_obj_as(
                        type_=Telescope,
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

    def get_telescope(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Telescope]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Telescope]
            Found
        """
        _response = self._client_wrapper.httpx_client.request(
            f"telescopes/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Telescope,
                    parse_obj_as(
                        type_=Telescope,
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def register_telescope(
        self,
        *,
        name: str,
        aperture: float,
        mount: typing.Optional[Mount] = OMIT,
        retired: typing.Optional[str] = OMIT,
        reserved: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Telescope]:
        """
        Parameters
        ----------
        name : str

        aperture : float

        mount : typing.Optional[Mount]
            The mount, or null for a hand-held one.

        retired : typing.Optional[str]
            When it was retired.

        reserved : typing.Optional[typing.Any]
            Kept for later use.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Telescope]
            Registered
        """
        _response = await self._client_wrapper.httpx_client.request(
            "telescopes",
            method="POST",
            json={
                "name": name,
                "aperture": aperture,
                "mount": convert_and_respect_annotation_metadata(
                    object_=mount, annotation=typing.Optional[Mount], direction="write"
                ),
                "retired": retired,
                "reserved": reserved,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Telescope,
                    parse_obj_as(
                        type_=Telescope,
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

    async def get_telescope(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Telescope]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Telescope]
            Found
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"telescopes/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Telescope,
                    parse_obj_as(
                        type_=Telescope,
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
