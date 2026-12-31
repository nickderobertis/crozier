

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.document_block_list import DocumentBlockList
from ..types.document_block_type import DocumentBlockType
from .raw_client import AsyncRawDocumentBlockClient, RawDocumentBlockClient


class DocumentBlockClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDocumentBlockClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDocumentBlockClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDocumentBlockClient
        """
        return self._raw_client

    def list_document_block(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        type: typing.Optional[DocumentBlockType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentBlockList:
        """
        Returns a list of your document blocks. The document blocks are returned sorted by creation date, with the most recent document blocks appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        type : typing.Optional[DocumentBlockType]
            Filter document blocks by type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentBlockList
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document_block.list_document_block()
        """
        _response = self._raw_client.list_document_block(
            page=page, per_page=per_page, type=type, request_options=request_options
        )
        return _response.data


class AsyncDocumentBlockClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDocumentBlockClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDocumentBlockClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDocumentBlockClient
        """
        return self._raw_client

    async def list_document_block(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        type: typing.Optional[DocumentBlockType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentBlockList:
        """
        Returns a list of your document blocks. The document blocks are returned sorted by creation date, with the most recent document blocks appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        type : typing.Optional[DocumentBlockType]
            Filter document blocks by type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentBlockList
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document_block.list_document_block()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_document_block(
            page=page, per_page=per_page, type=type, request_options=request_options
        )
        return _response.data
