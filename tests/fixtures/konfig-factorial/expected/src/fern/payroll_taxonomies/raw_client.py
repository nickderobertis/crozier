

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.taxonomy import Taxonomy
from pydantic import ValidationError


class RawPayrollTaxonomiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_taxonomies(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        legal_entity_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Taxonomy]]:
        """
        This endpoint allows you to retrieve taxonomies for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Taxonomies id array

        legal_entity_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Legal Entities id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Taxonomy]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/taxonomies",
            method="GET",
            params={
                "ids": ids,
                "legal_entity_ids": legal_entity_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Taxonomy],
                    parse_obj_as(
                        type_=typing.List[Taxonomy],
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

    def get_a_taxonomy(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Taxonomy]:
        """
        This endpoint allows you to retrieve a taxonomy by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Taxonomy]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/taxonomies/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Taxonomy,
                    parse_obj_as(
                        type_=Taxonomy,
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


class AsyncRawPayrollTaxonomiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_taxonomies(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        legal_entity_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Taxonomy]]:
        """
        This endpoint allows you to retrieve taxonomies for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Taxonomies id array

        legal_entity_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Legal Entities id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Taxonomy]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/taxonomies",
            method="GET",
            params={
                "ids": ids,
                "legal_entity_ids": legal_entity_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Taxonomy],
                    parse_obj_as(
                        type_=typing.List[Taxonomy],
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

    async def get_a_taxonomy(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Taxonomy]:
        """
        This endpoint allows you to retrieve a taxonomy by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Taxonomy]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/taxonomies/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Taxonomy,
                    parse_obj_as(
                        type_=Taxonomy,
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
