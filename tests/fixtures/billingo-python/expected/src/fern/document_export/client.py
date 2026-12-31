

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.document_export_filter_extra import DocumentExportFilterExtra
from ..types.document_export_id import DocumentExportId
from ..types.document_export_other_options import DocumentExportOtherOptions
from ..types.document_export_query_type import DocumentExportQueryType
from ..types.document_export_sort_by import DocumentExportSortBy
from ..types.document_export_status import DocumentExportStatus
from ..types.document_export_type import DocumentExportType
from ..types.payment_method import PaymentMethod
from .raw_client import AsyncRawDocumentExportClient, RawDocumentExportClient


OMIT = typing.cast(typing.Any, ...)


class DocumentExportClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDocumentExportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDocumentExportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDocumentExportClient
        """
        return self._raw_client

    def create(
        self,
        *,
        query_type: DocumentExportQueryType,
        start_date: dt.date,
        end_date: dt.date,
        export_type: DocumentExportType,
        document_block_id: typing.Optional[int] = OMIT,
        number_start_year: typing.Optional[int] = OMIT,
        number_start_sequence: typing.Optional[int] = OMIT,
        number_end_year: typing.Optional[int] = OMIT,
        number_end_sequence: typing.Optional[int] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        sort_by: typing.Optional[DocumentExportSortBy] = OMIT,
        other_options: typing.Optional[DocumentExportOtherOptions] = OMIT,
        filter_extra: typing.Optional[DocumentExportFilterExtra] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentExportId:
        """
        Return with the id of the export.

        Parameters
        ----------
        query_type : DocumentExportQueryType

        start_date : dt.date

        end_date : dt.date

        export_type : DocumentExportType

        document_block_id : typing.Optional[int]

        number_start_year : typing.Optional[int]

        number_start_sequence : typing.Optional[int]

        number_end_year : typing.Optional[int]

        number_end_sequence : typing.Optional[int]

        payment_method : typing.Optional[PaymentMethod]

        sort_by : typing.Optional[DocumentExportSortBy]

        other_options : typing.Optional[DocumentExportOtherOptions]

        filter_extra : typing.Optional[DocumentExportFilterExtra]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentExportId
            Export job ID returned.

        Examples
        --------
        import datetime

        from fern import DocumentExportQueryType, DocumentExportType, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document_export.create(
            query_type=DocumentExportQueryType.FULFILLMENT_DATE,
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            export_type=DocumentExportType.ARMADA,
        )
        """
        _response = self._raw_client.create(
            query_type=query_type,
            start_date=start_date,
            end_date=end_date,
            export_type=export_type,
            document_block_id=document_block_id,
            number_start_year=number_start_year,
            number_start_sequence=number_start_sequence,
            number_end_year=number_end_year,
            number_end_sequence=number_end_sequence,
            payment_method=payment_method,
            sort_by=sort_by,
            other_options=other_options,
            filter_extra=filter_extra,
            request_options=request_options,
        )
        return _response.data

    def download(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[bytes]:
        """
        Return the exported file.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Document export file.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document_export.download(
            id="id",
        )
        """
        with self._raw_client.download(id, request_options=request_options) as r:
            yield from r.data

    def poll(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DocumentExportStatus:
        """
        Return state of the given export.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentExportStatus
            Export job status returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.document_export.poll(
            id="id",
        )
        """
        _response = self._raw_client.poll(id, request_options=request_options)
        return _response.data


class AsyncDocumentExportClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDocumentExportClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDocumentExportClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDocumentExportClient
        """
        return self._raw_client

    async def create(
        self,
        *,
        query_type: DocumentExportQueryType,
        start_date: dt.date,
        end_date: dt.date,
        export_type: DocumentExportType,
        document_block_id: typing.Optional[int] = OMIT,
        number_start_year: typing.Optional[int] = OMIT,
        number_start_sequence: typing.Optional[int] = OMIT,
        number_end_year: typing.Optional[int] = OMIT,
        number_end_sequence: typing.Optional[int] = OMIT,
        payment_method: typing.Optional[PaymentMethod] = OMIT,
        sort_by: typing.Optional[DocumentExportSortBy] = OMIT,
        other_options: typing.Optional[DocumentExportOtherOptions] = OMIT,
        filter_extra: typing.Optional[DocumentExportFilterExtra] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DocumentExportId:
        """
        Return with the id of the export.

        Parameters
        ----------
        query_type : DocumentExportQueryType

        start_date : dt.date

        end_date : dt.date

        export_type : DocumentExportType

        document_block_id : typing.Optional[int]

        number_start_year : typing.Optional[int]

        number_start_sequence : typing.Optional[int]

        number_end_year : typing.Optional[int]

        number_end_sequence : typing.Optional[int]

        payment_method : typing.Optional[PaymentMethod]

        sort_by : typing.Optional[DocumentExportSortBy]

        other_options : typing.Optional[DocumentExportOtherOptions]

        filter_extra : typing.Optional[DocumentExportFilterExtra]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentExportId
            Export job ID returned.

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, DocumentExportQueryType, DocumentExportType

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document_export.create(
                query_type=DocumentExportQueryType.FULFILLMENT_DATE,
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                export_type=DocumentExportType.ARMADA,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            query_type=query_type,
            start_date=start_date,
            end_date=end_date,
            export_type=export_type,
            document_block_id=document_block_id,
            number_start_year=number_start_year,
            number_start_sequence=number_start_sequence,
            number_end_year=number_end_year,
            number_end_sequence=number_end_sequence,
            payment_method=payment_method,
            sort_by=sort_by,
            other_options=other_options,
            filter_extra=filter_extra,
            request_options=request_options,
        )
        return _response.data

    async def download(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Return the exported file.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Document export file.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document_export.download(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.download(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def poll(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> DocumentExportStatus:
        """
        Return state of the given export.

        Parameters
        ----------
        id : str
            The ID from create document export endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentExportStatus
            Export job status returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.document_export.poll(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.poll(id, request_options=request_options)
        return _response.data
