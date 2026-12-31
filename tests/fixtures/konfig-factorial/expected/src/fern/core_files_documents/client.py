

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.document import Document
from .raw_client import AsyncRawCoreFilesDocumentsClient, RawCoreFilesDocumentsClient


OMIT = typing.cast(typing.Any, ...)


class CoreFilesDocumentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreFilesDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreFilesDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreFilesDocumentsClient
        """
        return self._raw_client

    def get_a_collection_of_documents(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        folder_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Document]:
        """
        Get a collection of Documents given an employee or a folder

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Retrieves the list of documents by employee id

        folder_id : typing.Optional[int]
            Retrieves the list of documents by folder id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Document]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_documents.get_a_collection_of_documents()
        """
        _response = self._raw_client.get_a_collection_of_documents(
            employee_id=employee_id, folder_id=folder_id, request_options=request_options
        )
        return _response.data

    def create_a_document(
        self,
        *,
        filename: str,
        file: core.File,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        public: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.List[int]] = OMIT,
        is_pending_assignment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a Document

        Parameters
        ----------
        filename : str

        file : core.File
            See core.File for more documentation

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        public : typing.Optional[bool]

        signees : typing.Optional[typing.List[int]]

        is_pending_assignment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_documents.create_a_document(
            filename="filename",
        )
        """
        _response = self._raw_client.create_a_document(
            filename=filename,
            file=file,
            employee_id=employee_id,
            folder_id=folder_id,
            request_esignature=request_esignature,
            public=public,
            signees=signees,
            is_pending_assignment=is_pending_assignment,
            request_options=request_options,
        )
        return _response.data

    def get_a_document_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Document:
        """
        Get a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_documents.get_a_document_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_document_by_id(id, request_options=request_options)
        return _response.data

    def update_a_document_by_id(
        self,
        id: str,
        *,
        public: typing.Optional[bool] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Update a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        public : typing.Optional[bool]

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        signees : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_documents.update_a_document_by_id(
            id="id",
        )
        """
        _response = self._raw_client.update_a_document_by_id(
            id,
            public=public,
            employee_id=employee_id,
            folder_id=folder_id,
            request_esignature=request_esignature,
            signees=signees,
            request_options=request_options,
        )
        return _response.data

    def delete_a_document_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Document:
        """
        Delete a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_files_documents.delete_a_document_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_document_by_id(id, request_options=request_options)
        return _response.data


class AsyncCoreFilesDocumentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreFilesDocumentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreFilesDocumentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreFilesDocumentsClient
        """
        return self._raw_client

    async def get_a_collection_of_documents(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        folder_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Document]:
        """
        Get a collection of Documents given an employee or a folder

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Retrieves the list of documents by employee id

        folder_id : typing.Optional[int]
            Retrieves the list of documents by folder id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Document]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_documents.get_a_collection_of_documents()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_collection_of_documents(
            employee_id=employee_id, folder_id=folder_id, request_options=request_options
        )
        return _response.data

    async def create_a_document(
        self,
        *,
        filename: str,
        file: core.File,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        public: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.List[int]] = OMIT,
        is_pending_assignment: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Create a Document

        Parameters
        ----------
        filename : str

        file : core.File
            See core.File for more documentation

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        public : typing.Optional[bool]

        signees : typing.Optional[typing.List[int]]

        is_pending_assignment : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_documents.create_a_document(
                filename="filename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_document(
            filename=filename,
            file=file,
            employee_id=employee_id,
            folder_id=folder_id,
            request_esignature=request_esignature,
            public=public,
            signees=signees,
            is_pending_assignment=is_pending_assignment,
            request_options=request_options,
        )
        return _response.data

    async def get_a_document_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Document:
        """
        Get a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_documents.get_a_document_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_document_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_document_by_id(
        self,
        id: str,
        *,
        public: typing.Optional[bool] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        folder_id: typing.Optional[int] = OMIT,
        request_esignature: typing.Optional[bool] = OMIT,
        signees: typing.Optional[typing.Sequence[int]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Update a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        public : typing.Optional[bool]

        employee_id : typing.Optional[int]

        folder_id : typing.Optional[int]

        request_esignature : typing.Optional[bool]

        signees : typing.Optional[typing.Sequence[int]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_documents.update_a_document_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_document_by_id(
            id,
            public=public,
            employee_id=employee_id,
            folder_id=folder_id,
            request_esignature=request_esignature,
            signees=signees,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_document_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Document:
        """
        Delete a Document by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_files_documents.delete_a_document_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_document_by_id(id, request_options=request_options)
        return _response.data
