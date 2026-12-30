

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.lamp import Lamp
from ..types.receipt import Receipt
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawLampsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def check_lamps(
        self, *, request: typing.Sequence[Lamp], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Receipt]:
        """
        Parameters
        ----------
        request : typing.Sequence[Lamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Receipt]
            Done.
        """
        _response = self._client_wrapper.httpx_client.request(
            "lamps/checks",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Lamp], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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

    def replace_anything(
        self, *, request: typing.Sequence[typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Receipt]:
        """
        Parameters
        ----------
        request : typing.Sequence[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Receipt]
            Done.
        """
        _response = self._client_wrapper.httpx_client.request(
            "lamps/anything",
            method="PUT",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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

    def update_lamp(
        self,
        lamp_id: str,
        *,
        colour: str,
        size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Receipt]:
        """
        Parameters
        ----------
        lamp_id : str

        colour : str

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Receipt]
            Done.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"lamps/{encode_path_param(lamp_id)}",
            method="PUT",
            json={
                "colour": colour,
                "size": size,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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

    def note_lamp(
        self,
        lamp_id: str,
        *,
        note: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        colour: typing.Optional[str] = OMIT,
        size: typing.Optional[int] = OMIT,
        links: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Receipt]:
        """
        Parameters
        ----------
        lamp_id : str

        note : typing.Optional[str]

        id : typing.Optional[str]

        colour : typing.Optional[str]

        size : typing.Optional[int]

        links : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Receipt]
            Done.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"lamps/{encode_path_param(lamp_id)}/notes",
            method="POST",
            json={
                "note": note,
                "id": id,
                "colour": colour,
                "size": size,
                "links": links,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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


class AsyncRawLampsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def check_lamps(
        self, *, request: typing.Sequence[Lamp], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Receipt]:
        """
        Parameters
        ----------
        request : typing.Sequence[Lamp]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Receipt]
            Done.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lamps/checks",
            method="POST",
            json=convert_and_respect_annotation_metadata(
                object_=request, annotation=typing.Sequence[Lamp], direction="write"
            ),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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

    async def replace_anything(
        self, *, request: typing.Sequence[typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Receipt]:
        """
        Parameters
        ----------
        request : typing.Sequence[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Receipt]
            Done.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "lamps/anything",
            method="PUT",
            json=request,
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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

    async def update_lamp(
        self,
        lamp_id: str,
        *,
        colour: str,
        size: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Receipt]:
        """
        Parameters
        ----------
        lamp_id : str

        colour : str

        size : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Receipt]
            Done.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"lamps/{encode_path_param(lamp_id)}",
            method="PUT",
            json={
                "colour": colour,
                "size": size,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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

    async def note_lamp(
        self,
        lamp_id: str,
        *,
        note: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        colour: typing.Optional[str] = OMIT,
        size: typing.Optional[int] = OMIT,
        links: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Receipt]:
        """
        Parameters
        ----------
        lamp_id : str

        note : typing.Optional[str]

        id : typing.Optional[str]

        colour : typing.Optional[str]

        size : typing.Optional[int]

        links : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Receipt]
            Done.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"lamps/{encode_path_param(lamp_id)}/notes",
            method="POST",
            json={
                "note": note,
                "id": id,
                "colour": colour,
                "size": size,
                "links": links,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Receipt,
                    parse_obj_as(
                        type_=Receipt,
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
