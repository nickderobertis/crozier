

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDocumentsClient, RawDocumentsClient
from .types.post_employees_id_documents_request_status import PostEmployeesIdDocumentsRequestStatus
from .types.post_employees_id_documents_request_visible_to import PostEmployeesIdDocumentsRequestVisibleTo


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

    def get_all_employee_documents(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.documents.get_all_employee_documents()
        """
        _response = self._raw_client.get_all_employee_documents(request_options=request_options)
        return _response.data

    def get_documents_for_specific_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.documents.get_documents_for_specific_employee(
            id=1,
        )
        """
        _response = self._raw_client.get_documents_for_specific_employee(id, request_options=request_options)
        return _response.data

    def create_an_employee_document_admin(
        self,
        id: int,
        *,
        document: typing.Optional[int] = OMIT,
        attachment: typing.Optional[str] = OMIT,
        valid_until: typing.Optional[dt.date] = OMIT,
        details: typing.Optional[str] = OMIT,
        visible_to: typing.Optional[PostEmployeesIdDocumentsRequestVisibleTo] = OMIT,
        status: typing.Optional[PostEmployeesIdDocumentsRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Admin-only. Creates a document for employee `{id}`. Upload the file first via `POST /employees/documents/file-upload` (multipart field `file`) and pass the returned name as `attachment`.

        Parameters
        ----------
        id : int
            Resource ID

        document : typing.Optional[int]
            Document-type id (from the Documents lookup).

        attachment : typing.Optional[str]
            File name returned by the file-upload endpoint.

        valid_until : typing.Optional[dt.date]

        details : typing.Optional[str]

        visible_to : typing.Optional[PostEmployeesIdDocumentsRequestVisibleTo]

        status : typing.Optional[PostEmployeesIdDocumentsRequestStatus]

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
        client.documents.create_an_employee_document_admin(
            id=1,
        )
        """
        _response = self._raw_client.create_an_employee_document_admin(
            id,
            document=document,
            attachment=attachment,
            valid_until=valid_until,
            details=details,
            visible_to=visible_to,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_single_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.documents.get_single_document(
            id=1,
        )
        """
        _response = self._raw_client.get_single_document(id, request_options=request_options)
        return _response.data

    def delete_an_employee_document_admin(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Admin-only. Deletes the document and its backing file.

        Parameters
        ----------
        id : int
            Resource ID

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
        client.documents.delete_an_employee_document_admin(
            id=1,
        )
        """
        _response = self._raw_client.delete_an_employee_document_admin(id, request_options=request_options)
        return _response.data

    def download_document_file(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
        client.documents.download_document_file(
            id=1,
        )
        """
        _response = self._raw_client.download_document_file(id, request_options=request_options)
        return _response.data

    def upload_a_document_file_admin(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Multipart upload — the form field **must** be named `file`. Returns the stored File name; pass it as `attachment` when creating the document.

        Parameters
        ----------
        file : typing.Optional[core.File]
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
        client.documents.upload_a_document_file_admin()
        """
        _response = self._raw_client.upload_a_document_file_admin(file=file, request_options=request_options)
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

    async def get_all_employee_documents(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.documents.get_all_employee_documents()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_employee_documents(request_options=request_options)
        return _response.data

    async def get_documents_for_specific_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.documents.get_documents_for_specific_employee(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_documents_for_specific_employee(id, request_options=request_options)
        return _response.data

    async def create_an_employee_document_admin(
        self,
        id: int,
        *,
        document: typing.Optional[int] = OMIT,
        attachment: typing.Optional[str] = OMIT,
        valid_until: typing.Optional[dt.date] = OMIT,
        details: typing.Optional[str] = OMIT,
        visible_to: typing.Optional[PostEmployeesIdDocumentsRequestVisibleTo] = OMIT,
        status: typing.Optional[PostEmployeesIdDocumentsRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Admin-only. Creates a document for employee `{id}`. Upload the file first via `POST /employees/documents/file-upload` (multipart field `file`) and pass the returned name as `attachment`.

        Parameters
        ----------
        id : int
            Resource ID

        document : typing.Optional[int]
            Document-type id (from the Documents lookup).

        attachment : typing.Optional[str]
            File name returned by the file-upload endpoint.

        valid_until : typing.Optional[dt.date]

        details : typing.Optional[str]

        visible_to : typing.Optional[PostEmployeesIdDocumentsRequestVisibleTo]

        status : typing.Optional[PostEmployeesIdDocumentsRequestStatus]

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
            await client.documents.create_an_employee_document_admin(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_an_employee_document_admin(
            id,
            document=document,
            attachment=attachment,
            valid_until=valid_until,
            details=details,
            visible_to=visible_to,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_single_document(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.documents.get_single_document(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_single_document(id, request_options=request_options)
        return _response.data

    async def delete_an_employee_document_admin(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Admin-only. Deletes the document and its backing file.

        Parameters
        ----------
        id : int
            Resource ID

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
            await client.documents.delete_an_employee_document_admin(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_employee_document_admin(id, request_options=request_options)
        return _response.data

    async def download_document_file(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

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
            await client.documents.download_document_file(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_document_file(id, request_options=request_options)
        return _response.data

    async def upload_a_document_file_admin(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Multipart upload — the form field **must** be named `file`. Returns the stored File name; pass it as `attachment` when creating the document.

        Parameters
        ----------
        file : typing.Optional[core.File]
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
            await client.documents.upload_a_document_file_admin()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_a_document_file_admin(file=file, request_options=request_options)
        return _response.data
