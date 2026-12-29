

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.search_response import SearchResponse
from pydantic import ValidationError


class RawSearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def corpus(
        self,
        *,
        q: str,
        bank: typing.Optional[str] = None,
        doc_kind: typing.Optional[str] = None,
        source_type: typing.Optional[str] = None,
        audience: typing.Optional[str] = None,
        active_only: typing.Optional[bool] = None,
        k: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SearchResponse]:
        """
        The passages most relevant to the query, each with an openable citation.

        Parameters
        ----------
        q : str

        bank : typing.Optional[str]

        doc_kind : typing.Optional[str]
            campaign | product | fee | ...

        source_type : typing.Optional[str]
            web | pdf. Omitted searches both together -- the point of the single collection. Set it only to narrow.

        audience : typing.Optional[str]
            retail | corporate

        active_only : typing.Optional[bool]
            Hide expired campaigns. Leave on.

        k : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SearchResponse]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/search",
            method="GET",
            params={
                "q": q,
                "bank": bank,
                "doc_kind": doc_kind,
                "source_type": source_type,
                "audience": audience,
                "active_only": active_only,
                "k": k,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResponse,
                    parse_obj_as(
                        type_=SearchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def corpus(
        self,
        *,
        q: str,
        bank: typing.Optional[str] = None,
        doc_kind: typing.Optional[str] = None,
        source_type: typing.Optional[str] = None,
        audience: typing.Optional[str] = None,
        active_only: typing.Optional[bool] = None,
        k: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SearchResponse]:
        """
        The passages most relevant to the query, each with an openable citation.

        Parameters
        ----------
        q : str

        bank : typing.Optional[str]

        doc_kind : typing.Optional[str]
            campaign | product | fee | ...

        source_type : typing.Optional[str]
            web | pdf. Omitted searches both together -- the point of the single collection. Set it only to narrow.

        audience : typing.Optional[str]
            retail | corporate

        active_only : typing.Optional[bool]
            Hide expired campaigns. Leave on.

        k : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SearchResponse]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/search",
            method="GET",
            params={
                "q": q,
                "bank": bank,
                "doc_kind": doc_kind,
                "source_type": source_type,
                "audience": audience,
                "active_only": active_only,
                "k": k,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchResponse,
                    parse_obj_as(
                        type_=SearchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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
