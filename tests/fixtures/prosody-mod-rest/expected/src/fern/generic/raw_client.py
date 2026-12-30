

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
from ..types.kind import Kind
from ..types.stanza import Stanza
from ..types.to import To
from ..types.type import Type
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawGenericClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def send_stanzas_and_receive_responses_webhooks_work_the_same_way(
        self, *, request: Stanza, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        request : Stanza

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            "rest",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Stanza, direction="write"),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    def even_more_res_tful_mapping_with_certain_components_in_the_path(
        self,
        kind: Kind,
        type: Type,
        to: To,
        *,
        request: Stanza,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Stanza]:
        """
        Parameters
        ----------
        kind : Kind

        type : Type

        to : To

        request : Stanza

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"rest/{encode_path_param(kind)}/{encode_path_param(type)}/{encode_path_param(to)}",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Stanza, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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


class AsyncRawGenericClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def send_stanzas_and_receive_responses_webhooks_work_the_same_way(
        self, *, request: Stanza, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        request : Stanza

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "rest",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Stanza, direction="write"),
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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

    async def even_more_res_tful_mapping_with_certain_components_in_the_path(
        self,
        kind: Kind,
        type: Type,
        to: To,
        *,
        request: Stanza,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Stanza]:
        """
        Parameters
        ----------
        kind : Kind

        type : Type

        to : To

        request : Stanza

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Stanza]
            The stanza was sent and returned a response.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"rest/{encode_path_param(kind)}/{encode_path_param(type)}/{encode_path_param(to)}",
            method="POST",
            json=convert_and_respect_annotation_metadata(object_=request, annotation=Stanza, direction="write"),
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Stanza,
                    parse_obj_as(
                        type_=Stanza,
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
