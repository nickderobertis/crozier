

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .core.serialization import convert_and_respect_annotation_metadata
from .types.label import Label
from .types.log import Log
from .types.log_state import LogState
from .types.reading import Reading
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_log(
        self,
        *,
        name: str,
        state: typing.Optional[LogState] = OMIT,
        reading: typing.Optional[Reading] = OMIT,
        label: typing.Optional[Label] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Log]:
        """
        Parameters
        ----------
        name : str

        state : typing.Optional[LogState]

        reading : typing.Optional[Reading]

        label : typing.Optional[Label]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Log]
            The stored log.
        """
        _response = self._client_wrapper.httpx_client.request(
            "logs",
            method="POST",
            json={
                "name": name,
                "state": convert_and_respect_annotation_metadata(object_=state, annotation=LogState, direction="write"),
                "reading": convert_and_respect_annotation_metadata(
                    object_=reading, annotation=Reading, direction="write"
                ),
                "label": convert_and_respect_annotation_metadata(object_=label, annotation=Label, direction="write"),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Log,
                    parse_obj_as(
                        type_=Log,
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

    async def create_log(
        self,
        *,
        name: str,
        state: typing.Optional[LogState] = OMIT,
        reading: typing.Optional[Reading] = OMIT,
        label: typing.Optional[Label] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Log]:
        """
        Parameters
        ----------
        name : str

        state : typing.Optional[LogState]

        reading : typing.Optional[Reading]

        label : typing.Optional[Label]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Log]
            The stored log.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "logs",
            method="POST",
            json={
                "name": name,
                "state": convert_and_respect_annotation_metadata(object_=state, annotation=LogState, direction="write"),
                "reading": convert_and_respect_annotation_metadata(
                    object_=reading, annotation=Reading, direction="write"
                ),
                "label": convert_and_respect_annotation_metadata(object_=label, annotation=Label, direction="write"),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Log,
                    parse_obj_as(
                        type_=Log,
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
