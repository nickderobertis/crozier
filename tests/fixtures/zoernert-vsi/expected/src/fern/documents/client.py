

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDocumentsClient, RawDocumentsClient
from .types.delete_collections_collection_id_documents_document_id_response import (
    DeleteCollectionsCollectionIdDocumentsDocumentIdResponse,
)
from .types.get_collections_id_documents_response import GetCollectionsIdDocumentsResponse
from .types.post_collections_id_documents_create_text_request_type import (
    PostCollectionsIdDocumentsCreateTextRequestType,
)
from .types.post_collections_id_documents_create_text_response import PostCollectionsIdDocumentsCreateTextResponse
from .types.post_upload_collection_id_response import PostUploadCollectionIdResponse


OMIT = typing.cast(typing.Any, ...)


class DocumentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDocumentsClient
        """
        return self._raw_client

    def list_documents_in_collection(
        self,
        id: int,
        *,
        type: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCollectionsIdDocumentsResponse:
        """
        Parameters
        ----------
        id : int

        type : typing.Optional[str]
            Filter by document type

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsIdDocumentsResponse
            List of documents with pagination

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.documents.list_documents_in_collection(
            id=1,
        )
        """
        _response = self._raw_client.list_documents_in_collection(
            id, type=type, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def create_a_text_document_in_collection(
        self,
        id: int,
        *,
        title: str,
        content: str,
        type: typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsIdDocumentsCreateTextResponse:
        """
        Parameters
        ----------
        id : int

        title : str

        content : str

        type : typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCollectionsIdDocumentsCreateTextResponse
            Text document created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.documents.create_a_text_document_in_collection(
            id=1,
            title="title",
            content="content",
        )
        """
        _response = self._raw_client.create_a_text_document_in_collection(
            id, title=title, content=content, type=type, request_options=request_options
        )
        return _response.data

    def upload_file_to_collection_primary_endpoint(
        self, collection_id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> PostUploadCollectionIdResponse:
        """
        Primary file upload endpoint with real-time processing feedback

        Parameters
        ----------
        collection_id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostUploadCollectionIdResponse
            File uploaded and processed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.documents.upload_file_to_collection_primary_endpoint(
            collection_id=1,
        )
        """
        _response = self._raw_client.upload_file_to_collection_primary_endpoint(
            collection_id, file=file, request_options=request_options
        )
        return _response.data

    def upload_file_to_collection_alternative_endpoint(
        self, id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Alternative file upload endpoint - should work the same as /upload/{collectionId}

        Parameters
        ----------
        id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.documents.upload_file_to_collection_alternative_endpoint(
            id=1,
        )
        """
        _response = self._raw_client.upload_file_to_collection_alternative_endpoint(
            id, file=file, request_options=request_options
        )
        return _response.data

    def delete_document_from_collection(
        self, collection_id: int, document_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteCollectionsCollectionIdDocumentsDocumentIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        document_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteCollectionsCollectionIdDocumentsDocumentIdResponse
            Document deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.documents.delete_document_from_collection(
            collection_id=1,
            document_id=1,
        )
        """
        _response = self._raw_client.delete_document_from_collection(
            collection_id, document_id, request_options=request_options
        )
        return _response.data


class AsyncDocumentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDocumentsClient
        """
        return self._raw_client

    async def list_documents_in_collection(
        self,
        id: int,
        *,
        type: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCollectionsIdDocumentsResponse:
        """
        Parameters
        ----------
        id : int

        type : typing.Optional[str]
            Filter by document type

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsIdDocumentsResponse
            List of documents with pagination

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.documents.list_documents_in_collection(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_documents_in_collection(
            id, type=type, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def create_a_text_document_in_collection(
        self,
        id: int,
        *,
        title: str,
        content: str,
        type: typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsIdDocumentsCreateTextResponse:
        """
        Parameters
        ----------
        id : int

        title : str

        content : str

        type : typing.Optional[PostCollectionsIdDocumentsCreateTextRequestType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCollectionsIdDocumentsCreateTextResponse
            Text document created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.documents.create_a_text_document_in_collection(
                id=1,
                title="title",
                content="content",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_text_document_in_collection(
            id, title=title, content=content, type=type, request_options=request_options
        )
        return _response.data

    async def upload_file_to_collection_primary_endpoint(
        self, collection_id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> PostUploadCollectionIdResponse:
        """
        Primary file upload endpoint with real-time processing feedback

        Parameters
        ----------
        collection_id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostUploadCollectionIdResponse
            File uploaded and processed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.documents.upload_file_to_collection_primary_endpoint(
                collection_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file_to_collection_primary_endpoint(
            collection_id, file=file, request_options=request_options
        )
        return _response.data

    async def upload_file_to_collection_alternative_endpoint(
        self, id: int, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Alternative file upload endpoint - should work the same as /upload/{collectionId}

        Parameters
        ----------
        id : int

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.documents.upload_file_to_collection_alternative_endpoint(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file_to_collection_alternative_endpoint(
            id, file=file, request_options=request_options
        )
        return _response.data

    async def delete_document_from_collection(
        self, collection_id: int, document_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteCollectionsCollectionIdDocumentsDocumentIdResponse:
        """
        Parameters
        ----------
        collection_id : int

        document_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteCollectionsCollectionIdDocumentsDocumentIdResponse
            Document deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.documents.delete_document_from_collection(
                collection_id=1,
                document_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_document_from_collection(
            collection_id, document_id, request_options=request_options
        )
        return _response.data
