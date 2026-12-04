

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..types.fast_offbox_templatesets_response import FastOffboxTemplatesetsResponse
from ..types.fast_response400 import FastResponse400
from ..types.fast_response500 import FastResponse500
from .types.fast_offbox_templatesets_methods_item import FastOffboxTemplatesetsMethodsItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOffboxTemplatesetsManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def post_fast_offbox_templates(
        self,
        *,
        methods: typing.Sequence[FastOffboxTemplatesetsMethodsItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FastOffboxTemplatesetsResponse]:
        """
        Intended for managing Offbox Templatesets.

        Parameters
        ----------
        methods : typing.Sequence[FastOffboxTemplatesetsMethodsItem]
            a list of methods for Offbox Templates management

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FastOffboxTemplatesetsResponse]
            The rendered Templates as an array of JSON objects
        """
        _response = self._client_wrapper.httpx_client.request(
            "offbox-templatesets",
            method="POST",
            json={
                "methods": convert_and_respect_annotation_metadata(
                    object_=methods, annotation=typing.Sequence[FastOffboxTemplatesetsMethodsItem], direction="write"
                ),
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
                    FastOffboxTemplatesetsResponse,
                    parse_obj_as(
                        type_=FastOffboxTemplatesetsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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


class AsyncRawOffboxTemplatesetsManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def post_fast_offbox_templates(
        self,
        *,
        methods: typing.Sequence[FastOffboxTemplatesetsMethodsItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FastOffboxTemplatesetsResponse]:
        """
        Intended for managing Offbox Templatesets.

        Parameters
        ----------
        methods : typing.Sequence[FastOffboxTemplatesetsMethodsItem]
            a list of methods for Offbox Templates management

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FastOffboxTemplatesetsResponse]
            The rendered Templates as an array of JSON objects
        """
        _response = await self._client_wrapper.httpx_client.request(
            "offbox-templatesets",
            method="POST",
            json={
                "methods": convert_and_respect_annotation_metadata(
                    object_=methods, annotation=typing.Sequence[FastOffboxTemplatesetsMethodsItem], direction="write"
                ),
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
                    FastOffboxTemplatesetsResponse,
                    parse_obj_as(
                        type_=FastOffboxTemplatesetsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse400,
                        parse_obj_as(
                            type_=FastResponse400,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        FastResponse500,
                        parse_obj_as(
                            type_=FastResponse500,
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
