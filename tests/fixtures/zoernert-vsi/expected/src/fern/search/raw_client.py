

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from .types.get_collections_collection_id_snippets_chunk_id_response import (
    GetCollectionsCollectionIdSnippetsChunkIdResponse,
)
from .types.get_search_documents_id_response import GetSearchDocumentsIdResponse
from .types.get_search_documents_id_similar_response import GetSearchDocumentsIdSimilarResponse
from .types.get_search_response import GetSearchResponse
from .types.post_collections_id_ask_response import PostCollectionsIdAskResponse
from .types.post_collections_id_search_response import PostCollectionsIdSearchResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_documents_in_collection(
        self,
        id: int,
        *,
        query: str,
        limit: typing.Optional[int] = OMIT,
        threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostCollectionsIdSearchResponse]:
        """
        Parameters
        ----------
        id : int

        query : str

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostCollectionsIdSearchResponse]
            Search results
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/search",
            method="POST",
            json={
                "query": query,
                "limit": limit,
                "threshold": threshold,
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
                    PostCollectionsIdSearchResponse,
                    parse_obj_as(
                        type_=PostCollectionsIdSearchResponse,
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

    def ask_ai_question_about_collection_documents(
        self,
        id: int,
        *,
        question: str,
        system_prompt: typing.Optional[str] = OMIT,
        max_results: typing.Optional[int] = OMIT,
        max_queries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostCollectionsIdAskResponse]:
        """
        Parameters
        ----------
        id : int

        question : str

        system_prompt : typing.Optional[str]
            Custom system prompt for AI

        max_results : typing.Optional[int]

        max_queries : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostCollectionsIdAskResponse]
            AI response with sources
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/ask",
            method="POST",
            json={
                "question": question,
                "systemPrompt": system_prompt,
                "maxResults": max_results,
                "maxQueries": max_queries,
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
                    PostCollectionsIdAskResponse,
                    parse_obj_as(
                        type_=PostCollectionsIdAskResponse,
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

    def get_document_snippet_by_chunk_id(
        self, collection_id: int, chunk_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetCollectionsCollectionIdSnippetsChunkIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        chunk_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCollectionsCollectionIdSnippetsChunkIdResponse]
            Document snippet content
        """
        _response = self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(collection_id)}/snippets/{encode_path_param(chunk_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionsCollectionIdSnippetsChunkIdResponse,
                    parse_obj_as(
                        type_=GetCollectionsCollectionIdSnippetsChunkIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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

    def search_across_users_collections(
        self,
        *,
        q: str,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSearchResponse]:
        """
        Parameters
        ----------
        q : str

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSearchResponse]
            Search results across user collections
        """
        _response = self._client_wrapper.httpx_client.request(
            "search",
            method="GET",
            params={
                "q": q,
                "limit": limit,
                "threshold": threshold,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchResponse,
                    parse_obj_as(
                        type_=GetSearchResponse,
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

    def get_document_content(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetSearchDocumentsIdResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSearchDocumentsIdResponse]
            Document content
        """
        _response = self._client_wrapper.httpx_client.request(
            f"search/documents/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchDocumentsIdResponse,
                    parse_obj_as(
                        type_=GetSearchDocumentsIdResponse,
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

    def get_similar_documents(
        self,
        id: int,
        *,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSearchDocumentsIdSimilarResponse]:
        """
        Parameters
        ----------
        id : int

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSearchDocumentsIdSimilarResponse]
            Similar documents
        """
        _response = self._client_wrapper.httpx_client.request(
            f"search/documents/{encode_path_param(id)}/similar",
            method="GET",
            params={
                "limit": limit,
                "threshold": threshold,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchDocumentsIdSimilarResponse,
                    parse_obj_as(
                        type_=GetSearchDocumentsIdSimilarResponse,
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


class AsyncRawSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_documents_in_collection(
        self,
        id: int,
        *,
        query: str,
        limit: typing.Optional[int] = OMIT,
        threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostCollectionsIdSearchResponse]:
        """
        Parameters
        ----------
        id : int

        query : str

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostCollectionsIdSearchResponse]
            Search results
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/search",
            method="POST",
            json={
                "query": query,
                "limit": limit,
                "threshold": threshold,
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
                    PostCollectionsIdSearchResponse,
                    parse_obj_as(
                        type_=PostCollectionsIdSearchResponse,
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

    async def ask_ai_question_about_collection_documents(
        self,
        id: int,
        *,
        question: str,
        system_prompt: typing.Optional[str] = OMIT,
        max_results: typing.Optional[int] = OMIT,
        max_queries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostCollectionsIdAskResponse]:
        """
        Parameters
        ----------
        id : int

        question : str

        system_prompt : typing.Optional[str]
            Custom system prompt for AI

        max_results : typing.Optional[int]

        max_queries : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostCollectionsIdAskResponse]
            AI response with sources
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(id)}/ask",
            method="POST",
            json={
                "question": question,
                "systemPrompt": system_prompt,
                "maxResults": max_results,
                "maxQueries": max_queries,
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
                    PostCollectionsIdAskResponse,
                    parse_obj_as(
                        type_=PostCollectionsIdAskResponse,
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

    async def get_document_snippet_by_chunk_id(
        self, collection_id: int, chunk_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetCollectionsCollectionIdSnippetsChunkIdResponse]:
        """
        Parameters
        ----------
        collection_id : int

        chunk_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCollectionsCollectionIdSnippetsChunkIdResponse]
            Document snippet content
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"collections/{encode_path_param(collection_id)}/snippets/{encode_path_param(chunk_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCollectionsCollectionIdSnippetsChunkIdResponse,
                    parse_obj_as(
                        type_=GetCollectionsCollectionIdSnippetsChunkIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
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

    async def search_across_users_collections(
        self,
        *,
        q: str,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSearchResponse]:
        """
        Parameters
        ----------
        q : str

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSearchResponse]
            Search results across user collections
        """
        _response = await self._client_wrapper.httpx_client.request(
            "search",
            method="GET",
            params={
                "q": q,
                "limit": limit,
                "threshold": threshold,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchResponse,
                    parse_obj_as(
                        type_=GetSearchResponse,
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

    async def get_document_content(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetSearchDocumentsIdResponse]:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSearchDocumentsIdResponse]
            Document content
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"search/documents/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchDocumentsIdResponse,
                    parse_obj_as(
                        type_=GetSearchDocumentsIdResponse,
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

    async def get_similar_documents(
        self,
        id: int,
        *,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSearchDocumentsIdSimilarResponse]:
        """
        Parameters
        ----------
        id : int

        limit : typing.Optional[int]

        threshold : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSearchDocumentsIdSimilarResponse]
            Similar documents
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"search/documents/{encode_path_param(id)}/similar",
            method="GET",
            params={
                "limit": limit,
                "threshold": threshold,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchDocumentsIdSimilarResponse,
                    parse_obj_as(
                        type_=GetSearchDocumentsIdSimilarResponse,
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
