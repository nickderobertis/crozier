

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attachment import Attachment
from .raw_client import AsyncRawErrandAttachmentsClient, RawErrandAttachmentsClient
from .types.create_attachment_request_document_type import CreateAttachmentRequestDocumentType
from .types.read_attachments_request_document_type import ReadAttachmentsRequestDocumentType
from .types.read_attachments_request_sender_role import ReadAttachmentsRequestSenderRole


OMIT = typing.cast(typing.Any, ...)


class ErrandAttachmentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawErrandAttachmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawErrandAttachmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawErrandAttachmentsClient
        """
        return self._raw_client

    def read_attachments(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        document_type: typing.Optional[ReadAttachmentsRequestDocumentType] = None,
        sender_role: typing.Optional[ReadAttachmentsRequestSenderRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attachment]:
        """
        Fetches all attachment metadata for the errand (application files, generated PDFs, manual uploads and conversation attachments), oldest first. Optionally filtered by documentType and/or sender role.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        document_type : typing.Optional[ReadAttachmentsRequestDocumentType]
            Only return attachments with this documentType

        sender_role : typing.Optional[ReadAttachmentsRequestSenderRole]
            Only return attachments from this sender

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attachment]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_attachments.read_attachments(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_attachments(
            municipality_id,
            namespace,
            errand_id,
            document_type=document_type,
            sender_role=sender_role,
            request_options=request_options,
        )
        return _response.data

    def create_attachment(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        file: core.File,
        document_type: typing.Optional[CreateAttachmentRequestDocumentType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Uploads a new attachment for the errand. The optional documentType tags what the file is: ERRAND (a plain manual upload, the default), CASE_DATA (a case-data document) or DECISION (a decision document). A CASE_DATA attachment is renamed to {errandNumber}.pdf and only one is allowed per errand — uploading a second returns 400.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        file : core.File
            See core.File for more documentation

        document_type : typing.Optional[CreateAttachmentRequestDocumentType]
            What the uploaded file is: ERRAND (a plain manual upload, the default), CASE_DATA (a case-data document) or DECISION (a decision document). Defaults to ERRAND when omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_attachments.create_attachment(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.create_attachment(
            municipality_id,
            namespace,
            errand_id,
            file=file,
            document_type=document_type,
            request_options=request_options,
        )
        return _response.data

    def read_attachment(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attachment:
        """
        Fetches the attachment metadata

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        attachment_id : str
            Attachment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attachment
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_attachments.read_attachment(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            attachment_id="attachmentId",
        )
        """
        _response = self._raw_client.read_attachment(
            municipality_id, namespace, errand_id, attachment_id, request_options=request_options
        )
        return _response.data

    def delete_attachment(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the attachment

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        attachment_id : str
            Attachment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_attachments.delete_attachment(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            attachment_id="attachmentId",
        )
        """
        _response = self._raw_client.delete_attachment(
            municipality_id, namespace, errand_id, attachment_id, request_options=request_options
        )
        return _response.data

    def stream_attachment_file1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Streams the attachment file content

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        attachment_id : str
            Attachment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_attachments.stream_attachment_file1(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            attachment_id="attachmentId",
        )
        """
        _response = self._raw_client.stream_attachment_file1(
            municipality_id, namespace, errand_id, attachment_id, request_options=request_options
        )
        return _response.data


class AsyncErrandAttachmentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawErrandAttachmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawErrandAttachmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawErrandAttachmentsClient
        """
        return self._raw_client

    async def read_attachments(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        document_type: typing.Optional[ReadAttachmentsRequestDocumentType] = None,
        sender_role: typing.Optional[ReadAttachmentsRequestSenderRole] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attachment]:
        """
        Fetches all attachment metadata for the errand (application files, generated PDFs, manual uploads and conversation attachments), oldest first. Optionally filtered by documentType and/or sender role.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        document_type : typing.Optional[ReadAttachmentsRequestDocumentType]
            Only return attachments with this documentType

        sender_role : typing.Optional[ReadAttachmentsRequestSenderRole]
            Only return attachments from this sender

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attachment]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_attachments.read_attachments(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_attachments(
            municipality_id,
            namespace,
            errand_id,
            document_type=document_type,
            sender_role=sender_role,
            request_options=request_options,
        )
        return _response.data

    async def create_attachment(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        file: core.File,
        document_type: typing.Optional[CreateAttachmentRequestDocumentType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Uploads a new attachment for the errand. The optional documentType tags what the file is: ERRAND (a plain manual upload, the default), CASE_DATA (a case-data document) or DECISION (a decision document). A CASE_DATA attachment is renamed to {errandNumber}.pdf and only one is allowed per errand — uploading a second returns 400.

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        file : core.File
            See core.File for more documentation

        document_type : typing.Optional[CreateAttachmentRequestDocumentType]
            What the uploaded file is: ERRAND (a plain manual upload, the default), CASE_DATA (a case-data document) or DECISION (a decision document). Defaults to ERRAND when omitted.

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
            await client.errand_attachments.create_attachment(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_attachment(
            municipality_id,
            namespace,
            errand_id,
            file=file,
            document_type=document_type,
            request_options=request_options,
        )
        return _response.data

    async def read_attachment(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attachment:
        """
        Fetches the attachment metadata

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        attachment_id : str
            Attachment id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attachment
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_attachments.read_attachment(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                attachment_id="attachmentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_attachment(
            municipality_id, namespace, errand_id, attachment_id, request_options=request_options
        )
        return _response.data

    async def delete_attachment(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes the attachment

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        attachment_id : str
            Attachment id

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
            await client.errand_attachments.delete_attachment(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                attachment_id="attachmentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_attachment(
            municipality_id, namespace, errand_id, attachment_id, request_options=request_options
        )
        return _response.data

    async def stream_attachment_file1(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        attachment_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Streams the attachment file content

        Parameters
        ----------
        municipality_id : str
            Municipality id

        namespace : str
            Namespace

        errand_id : str
            Errand id

        attachment_id : str
            Attachment id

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
            await client.errand_attachments.stream_attachment_file1(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                attachment_id="attachmentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stream_attachment_file1(
            municipality_id, namespace, errand_id, attachment_id, request_options=request_options
        )
        return _response.data
