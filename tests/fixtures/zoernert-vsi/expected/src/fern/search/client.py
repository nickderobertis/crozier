

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSearchClient, RawSearchClient
from .types.get_collections_collection_id_snippets_chunk_id_response import (
    GetCollectionsCollectionIdSnippetsChunkIdResponse,
)
from .types.get_search_documents_id_response import GetSearchDocumentsIdResponse
from .types.get_search_documents_id_similar_response import GetSearchDocumentsIdSimilarResponse
from .types.get_search_response import GetSearchResponse
from .types.post_collections_id_ask_response import PostCollectionsIdAskResponse
from .types.post_collections_id_search_response import PostCollectionsIdSearchResponse


OMIT = typing.cast(typing.Any, ...)


class SearchClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSearchClient
        """
        return self._raw_client

    def search_documents_in_collection(
        self,
        id: int,
        *,
        query: str,
        limit: typing.Optional[int] = OMIT,
        threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsIdSearchResponse:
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
        PostCollectionsIdSearchResponse
            Search results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search.search_documents_in_collection(
            id=1,
            query="query",
        )
        """
        _response = self._raw_client.search_documents_in_collection(
            id, query=query, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data

    def ask_ai_question_about_collection_documents(
        self,
        id: int,
        *,
        question: str,
        system_prompt: typing.Optional[str] = OMIT,
        max_results: typing.Optional[int] = OMIT,
        max_queries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsIdAskResponse:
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
        PostCollectionsIdAskResponse
            AI response with sources

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search.ask_ai_question_about_collection_documents(
            id=1,
            question="question",
        )
        """
        _response = self._raw_client.ask_ai_question_about_collection_documents(
            id,
            question=question,
            system_prompt=system_prompt,
            max_results=max_results,
            max_queries=max_queries,
            request_options=request_options,
        )
        return _response.data

    def get_document_snippet_by_chunk_id(
        self, collection_id: int, chunk_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionsCollectionIdSnippetsChunkIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        chunk_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsCollectionIdSnippetsChunkIdResponse
            Document snippet content

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search.get_document_snippet_by_chunk_id(
            collection_id=1,
            chunk_id="chunkId",
        )
        """
        _response = self._raw_client.get_document_snippet_by_chunk_id(
            collection_id, chunk_id, request_options=request_options
        )
        return _response.data

    def search_across_users_collections(
        self,
        *,
        q: str,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSearchResponse:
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
        GetSearchResponse
            Search results across user collections

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search.search_across_users_collections(
            q="q",
        )
        """
        _response = self._raw_client.search_across_users_collections(
            q=q, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data

    def get_document_content(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSearchDocumentsIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSearchDocumentsIdResponse
            Document content

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search.get_document_content(
            id=1,
        )
        """
        _response = self._raw_client.get_document_content(id, request_options=request_options)
        return _response.data

    def get_similar_documents(
        self,
        id: int,
        *,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSearchDocumentsIdSimilarResponse:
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
        GetSearchDocumentsIdSimilarResponse
            Similar documents

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.search.get_similar_documents(
            id=1,
        )
        """
        _response = self._raw_client.get_similar_documents(
            id, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data


class AsyncSearchClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSearchClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSearchClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSearchClient
        """
        return self._raw_client

    async def search_documents_in_collection(
        self,
        id: int,
        *,
        query: str,
        limit: typing.Optional[int] = OMIT,
        threshold: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsIdSearchResponse:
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
        PostCollectionsIdSearchResponse
            Search results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.search_documents_in_collection(
                id=1,
                query="query",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_documents_in_collection(
            id, query=query, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data

    async def ask_ai_question_about_collection_documents(
        self,
        id: int,
        *,
        question: str,
        system_prompt: typing.Optional[str] = OMIT,
        max_results: typing.Optional[int] = OMIT,
        max_queries: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsIdAskResponse:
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
        PostCollectionsIdAskResponse
            AI response with sources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.ask_ai_question_about_collection_documents(
                id=1,
                question="question",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ask_ai_question_about_collection_documents(
            id,
            question=question,
            system_prompt=system_prompt,
            max_results=max_results,
            max_queries=max_queries,
            request_options=request_options,
        )
        return _response.data

    async def get_document_snippet_by_chunk_id(
        self, collection_id: int, chunk_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionsCollectionIdSnippetsChunkIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        chunk_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsCollectionIdSnippetsChunkIdResponse
            Document snippet content

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.get_document_snippet_by_chunk_id(
                collection_id=1,
                chunk_id="chunkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_document_snippet_by_chunk_id(
            collection_id, chunk_id, request_options=request_options
        )
        return _response.data

    async def search_across_users_collections(
        self,
        *,
        q: str,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSearchResponse:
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
        GetSearchResponse
            Search results across user collections

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.search_across_users_collections(
                q="q",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_across_users_collections(
            q=q, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data

    async def get_document_content(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSearchDocumentsIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSearchDocumentsIdResponse
            Document content

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.get_document_content(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_document_content(id, request_options=request_options)
        return _response.data

    async def get_similar_documents(
        self,
        id: int,
        *,
        limit: typing.Optional[int] = None,
        threshold: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSearchDocumentsIdSimilarResponse:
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
        GetSearchDocumentsIdSimilarResponse
            Similar documents

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.search.get_similar_documents(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_similar_documents(
            id, limit=limit, threshold=threshold, request_options=request_options
        )
        return _response.data
