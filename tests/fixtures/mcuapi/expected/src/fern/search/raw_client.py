

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from .types.get_api_v1search_request_type import GetApiV1SearchRequestType
from .types.get_api_v1search_response import GetApiV1SearchResponse
from pydantic import ValidationError


class RawSearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_across_movies_tvshows_characters_and_people(
        self,
        *,
        q: str,
        type: typing.Optional[GetApiV1SearchRequestType] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetApiV1SearchResponse]:
        """
        Unified search over movies, tvshows, characters (name and alias), and people, ranked in Postgres by pg_trgm similarity() (typo-tolerant) then by title/name. Each hit carries the same full presented record and _links as its own resource endpoint, tagged with a type discriminator.

        Parameters
        ----------
        q : str
            Search text. Required.

        type : typing.Optional[GetApiV1SearchRequestType]
            Narrow to a single content type. Defaults to searching all four.

        page : typing.Optional[int]
            Page number for pagination

        limit : typing.Optional[int]
            Limit of items to return. Defaults to 10; values above 100 are capped at 100.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV1SearchResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/search",
            method="GET",
            params={
                "q": q,
                "type": type,
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV1SearchResponse,
                    parse_obj_as(
                        type_=GetApiV1SearchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_across_movies_tvshows_characters_and_people(
        self,
        *,
        q: str,
        type: typing.Optional[GetApiV1SearchRequestType] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetApiV1SearchResponse]:
        """
        Unified search over movies, tvshows, characters (name and alias), and people, ranked in Postgres by pg_trgm similarity() (typo-tolerant) then by title/name. Each hit carries the same full presented record and _links as its own resource endpoint, tagged with a type discriminator.

        Parameters
        ----------
        q : str
            Search text. Required.

        type : typing.Optional[GetApiV1SearchRequestType]
            Narrow to a single content type. Defaults to searching all four.

        page : typing.Optional[int]
            Page number for pagination

        limit : typing.Optional[int]
            Limit of items to return. Defaults to 10; values above 100 are capped at 100.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV1SearchResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/search",
            method="GET",
            params={
                "q": q,
                "type": type,
                "page": page,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV1SearchResponse,
                    parse_obj_as(
                        type_=GetApiV1SearchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
