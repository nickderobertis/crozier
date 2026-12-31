

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.document_list_response import DocumentListResponse
from ..types.document_response import DocumentResponse
from ..types.null_data_response import NullDataResponse
from .raw_client import AsyncRawDocumentsClient, RawDocumentsClient
from .types.document_create_request_type import DocumentCreateRequestType
from .types.document_create_request_visibility import DocumentCreateRequestVisibility
from .types.document_update_request_visibility import DocumentUpdateRequestVisibility
from .types.list_documents_request_type import ListDocumentsRequestType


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

    def list_documents(
        self,
        *,
        type: typing.Optional[ListDocumentsRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentListResponse:
        """
        Lists the authenticated user's documents (resumes, cover letters, portfolios, link-in-bio
        pages), optionally filtered by type. Soft-deleted documents are excluded.

        Parameters
        ----------
        type : typing.Optional[ListDocumentsRequestType]
            Filter documents by type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentListResponse
            Documents fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.documents.list_documents()
        """
        _response = self._raw_client.list_documents(type=type, request_options=request_options)
        return _response.data

    def create_document(
        self,
        *,
        type: DocumentCreateRequestType,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        content: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        template_id: typing.Optional[str] = OMIT,
        visibility: typing.Optional[DocumentCreateRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentResponse:
        """
        Creates a new document. If no `content` is provided for a RESUME or COVER_LETTER, it is
        auto-seeded from the user's MasterProfile (when one exists). Free-tier users are limited to
        1 active document per type; upgrading removes that limit.

        Parameters
        ----------
        type : DocumentCreateRequestType

        id : typing.Optional[str]
            Optional client-generated id. If a document with this id already exists for the caller, it is returned as-is (idempotent create).

        title : typing.Optional[str]

        slug : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        content : typing.Optional[typing.Dict[str, typing.Any]]
            If omitted for RESUME/COVER_LETTER, content is auto-seeded from the user's MasterProfile when one exists.

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        template_id : typing.Optional[str]

        visibility : typing.Optional[DocumentCreateRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentResponse
            Document created successfully

        Examples
        --------
        from fern.documents import DocumentCreateRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.documents.create_document(
            type=DocumentCreateRequestType.RESUME,
            title="My Resume",
        )
        """
        _response = self._raw_client.create_document(
            type=type,
            id=id,
            title=title,
            slug=slug,
            tags=tags,
            content=content,
            metadata=metadata,
            template_id=template_id,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    def get_document(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DocumentResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentResponse
            Document fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.documents.get_document(
            id="id",
        )
        """
        _response = self._raw_client.get_document(id, request_options=request_options)
        return _response.data

    def delete_document(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> NullDataResponse:
        """
        Soft-deletes a document by setting `deletedAt`. The document is immediately excluded from
        list/get responses. Hard delete and restore exist at the service layer but are not exposed
        through any public route.

        `data` is `null` on success — the deleted document is not echoed back.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            Document deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.documents.delete_document(
            id="id",
        )
        """
        _response = self._raw_client.delete_document(id, request_options=request_options)
        return _response.data

    def update_document(
        self,
        id: str,
        *,
        revision: int,
        title: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        update_share_slug: typing.Optional[bool] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        content: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        template_id: typing.Optional[str] = OMIT,
        visibility: typing.Optional[DocumentUpdateRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentResponse:
        """
        Updates a document using optimistic concurrency control: `revision` must match the
        document's current revision or the request fails with `409`.

        Parameters
        ----------
        id : str

        revision : int
            Must match the document's current revision. Mismatch returns 409.

        title : typing.Optional[str]

        slug : typing.Optional[str]

        update_share_slug : typing.Optional[bool]
            When true and an active share link exists, its slug is updated to track the new document slug.

        tags : typing.Optional[typing.Sequence[str]]

        content : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        template_id : typing.Optional[str]

        visibility : typing.Optional[DocumentUpdateRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentResponse
            Document updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.documents.update_document(
            id="id",
            title="Updated Resume Title",
            revision=1,
        )
        """
        _response = self._raw_client.update_document(
            id,
            revision=revision,
            title=title,
            slug=slug,
            update_share_slug=update_share_slug,
            tags=tags,
            content=content,
            metadata=metadata,
            template_id=template_id,
            visibility=visibility,
            request_options=request_options,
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

    async def list_documents(
        self,
        *,
        type: typing.Optional[ListDocumentsRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentListResponse:
        """
        Lists the authenticated user's documents (resumes, cover letters, portfolios, link-in-bio
        pages), optionally filtered by type. Soft-deleted documents are excluded.

        Parameters
        ----------
        type : typing.Optional[ListDocumentsRequestType]
            Filter documents by type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentListResponse
            Documents fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.documents.list_documents()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_documents(type=type, request_options=request_options)
        return _response.data

    async def create_document(
        self,
        *,
        type: DocumentCreateRequestType,
        id: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        content: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        template_id: typing.Optional[str] = OMIT,
        visibility: typing.Optional[DocumentCreateRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentResponse:
        """
        Creates a new document. If no `content` is provided for a RESUME or COVER_LETTER, it is
        auto-seeded from the user's MasterProfile (when one exists). Free-tier users are limited to
        1 active document per type; upgrading removes that limit.

        Parameters
        ----------
        type : DocumentCreateRequestType

        id : typing.Optional[str]
            Optional client-generated id. If a document with this id already exists for the caller, it is returned as-is (idempotent create).

        title : typing.Optional[str]

        slug : typing.Optional[str]

        tags : typing.Optional[typing.Sequence[str]]

        content : typing.Optional[typing.Dict[str, typing.Any]]
            If omitted for RESUME/COVER_LETTER, content is auto-seeded from the user's MasterProfile when one exists.

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        template_id : typing.Optional[str]

        visibility : typing.Optional[DocumentCreateRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentResponse
            Document created successfully

        Examples
        --------
        import asyncio

        from fern.documents import DocumentCreateRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.documents.create_document(
                type=DocumentCreateRequestType.RESUME,
                title="My Resume",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_document(
            type=type,
            id=id,
            title=title,
            slug=slug,
            tags=tags,
            content=content,
            metadata=metadata,
            template_id=template_id,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    async def get_document(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DocumentResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentResponse
            Document fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.documents.get_document(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_document(id, request_options=request_options)
        return _response.data

    async def delete_document(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NullDataResponse:
        """
        Soft-deletes a document by setting `deletedAt`. The document is immediately excluded from
        list/get responses. Hard delete and restore exist at the service layer but are not exposed
        through any public route.

        `data` is `null` on success — the deleted document is not echoed back.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            Document deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.documents.delete_document(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_document(id, request_options=request_options)
        return _response.data

    async def update_document(
        self,
        id: str,
        *,
        revision: int,
        title: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        update_share_slug: typing.Optional[bool] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        content: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        template_id: typing.Optional[str] = OMIT,
        visibility: typing.Optional[DocumentUpdateRequestVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentResponse:
        """
        Updates a document using optimistic concurrency control: `revision` must match the
        document's current revision or the request fails with `409`.

        Parameters
        ----------
        id : str

        revision : int
            Must match the document's current revision. Mismatch returns 409.

        title : typing.Optional[str]

        slug : typing.Optional[str]

        update_share_slug : typing.Optional[bool]
            When true and an active share link exists, its slug is updated to track the new document slug.

        tags : typing.Optional[typing.Sequence[str]]

        content : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[typing.Dict[str, typing.Any]]

        template_id : typing.Optional[str]

        visibility : typing.Optional[DocumentUpdateRequestVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentResponse
            Document updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.documents.update_document(
                id="id",
                title="Updated Resume Title",
                revision=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_document(
            id,
            revision=revision,
            title=title,
            slug=slug,
            update_share_slug=update_share_slug,
            tags=tags,
            content=content,
            metadata=metadata,
            template_id=template_id,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data
