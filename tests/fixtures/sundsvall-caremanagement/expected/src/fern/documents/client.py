

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.document import Document
from ..types.document_metadata import DocumentMetadata
from .raw_client import AsyncRawDocumentsClient, RawDocumentsClient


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

    def list3(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Document]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Document]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.documents.list3(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.list3(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    def create_document(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type: str,
        heading: str,
        document_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type : str
            Document type (Lifecare 'Typ'/Dokumenttyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        document_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the document; optional

        created_by : typing.Optional[str]
            User id of the author (Lifecare 'Upprättad av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.documents.create_document(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            type="Brev",
            heading="Beslut om ekonomiskt bistånd 2025-05",
            document_date_time=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.create_document(
            municipality_id,
            namespace,
            errand_id,
            type=type,
            heading=heading,
            document_date_time=document_date_time,
            text=text,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def lock1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        locked_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        locked_by : typing.Optional[str]
            User id of whoever locks the document; optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.documents.lock1(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            document_id="documentId",
        )
        """
        _response = self._raw_client.lock1(
            municipality_id, namespace, errand_id, document_id, locked_by=locked_by, request_options=request_options
        )
        return _response.data

    def read2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.documents.read2(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            document_id="documentId",
        )
        """
        _response = self._raw_client.read2(
            municipality_id, namespace, errand_id, document_id, request_options=request_options
        )
        return _response.data

    def delete2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.documents.delete2(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            document_id="documentId",
        )
        """
        _response = self._raw_client.delete2(
            municipality_id, namespace, errand_id, document_id, request_options=request_options
        )
        return _response.data

    def update2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        type: str,
        heading: str,
        document_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        modified_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        type : str
            Document type (Lifecare 'Typ'/Dokumenttyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        document_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the document; optional

        modified_by : typing.Optional[str]
            User id of the editor (Lifecare 'Ändrat av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Successful operation

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi()
        client.documents.update2(
            municipality_id="municipalityId",
            namespace="namespace",
            errand_id="errandId",
            document_id="documentId",
            type="Brev",
            heading="Beslut om ekonomiskt bistånd 2025-05",
            document_date_time=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.update2(
            municipality_id,
            namespace,
            errand_id,
            document_id,
            type=type,
            heading=heading,
            document_date_time=document_date_time,
            text=text,
            modified_by=modified_by,
            request_options=request_options,
        )
        return _response.data

    def metadata1(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DocumentMetadata:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentMetadata
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.documents.metadata1(
            municipality_id="municipalityId",
            namespace="namespace",
        )
        """
        _response = self._raw_client.metadata1(municipality_id, namespace, request_options=request_options)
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

    async def list3(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Document]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Document]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.documents.list3(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list3(municipality_id, namespace, errand_id, request_options=request_options)
        return _response.data

    async def create_document(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        type: str,
        heading: str,
        document_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        type : str
            Document type (Lifecare 'Typ'/Dokumenttyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        document_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the document; optional

        created_by : typing.Optional[str]
            User id of the author (Lifecare 'Upprättad av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.documents.create_document(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                type="Brev",
                heading="Beslut om ekonomiskt bistånd 2025-05",
                document_date_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_document(
            municipality_id,
            namespace,
            errand_id,
            type=type,
            heading=heading,
            document_date_time=document_date_time,
            text=text,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def lock1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        locked_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        locked_by : typing.Optional[str]
            User id of whoever locks the document; optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.documents.lock1(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                document_id="documentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lock1(
            municipality_id, namespace, errand_id, document_id, locked_by=locked_by, request_options=request_options
        )
        return _response.data

    async def read2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.documents.read2(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                document_id="documentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read2(
            municipality_id, namespace, errand_id, document_id, request_options=request_options
        )
        return _response.data

    async def delete2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.documents.delete2(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                document_id="documentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete2(
            municipality_id, namespace, errand_id, document_id, request_options=request_options
        )
        return _response.data

    async def update2(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        document_id: str,
        *,
        type: str,
        heading: str,
        document_date_time: dt.datetime,
        text: typing.Optional[str] = OMIT,
        modified_by: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Document:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        document_id : str

        type : str
            Document type (Lifecare 'Typ'/Dokumenttyp)

        heading : str
            Heading (Lifecare 'Rubrik')

        document_date_time : dt.datetime
            Documented date and time (Lifecare 'Datum'/'Tid')

        text : typing.Optional[str]
            Free-text body of the document; optional

        modified_by : typing.Optional[str]
            User id of the editor (Lifecare 'Ändrat av'); optional

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Document
            Successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.documents.update2(
                municipality_id="municipalityId",
                namespace="namespace",
                errand_id="errandId",
                document_id="documentId",
                type="Brev",
                heading="Beslut om ekonomiskt bistånd 2025-05",
                document_date_time=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update2(
            municipality_id,
            namespace,
            errand_id,
            document_id,
            type=type,
            heading=heading,
            document_date_time=document_date_time,
            text=text,
            modified_by=modified_by,
            request_options=request_options,
        )
        return _response.data

    async def metadata1(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DocumentMetadata:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DocumentMetadata
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.documents.metadata1(
                municipality_id="municipalityId",
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.metadata1(municipality_id, namespace, request_options=request_options)
        return _response.data
