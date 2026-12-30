

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attachment import Attachment
from ..types.success import Success
from .raw_client import AsyncRawAttachmentsClient, RawAttachmentsClient
from .types.get_api_notes_id_attachments_request_thumb import GetApiNotesIdAttachmentsRequestThumb


OMIT = typing.cast(typing.Any, ...)


class AttachmentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAttachmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAttachmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAttachmentsClient
        """
        return self._raw_client

    def list_or_download_attachments(
        self,
        id: str,
        *,
        attachment_id: typing.Optional[str] = None,
        thumb: typing.Optional[GetApiNotesIdAttachmentsRequestThumb] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attachment]:
        """
        Without `attachmentId`, lists all attachments. With `attachmentId`, returns the file.

        Parameters
        ----------
        id : str

        attachment_id : typing.Optional[str]

        thumb : typing.Optional[GetApiNotesIdAttachmentsRequestThumb]
            Set to "1" to return the thumbnail instead of the full image (requires attachmentId)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attachment]
            Attachment list (without attachmentId) or file content (with attachmentId)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attachments.list_or_download_attachments(
            id="id",
        )
        """
        _response = self._raw_client.list_or_download_attachments(
            id, attachment_id=attachment_id, thumb=thumb, request_options=request_options
        )
        return _response.data

    def upload_an_image_attachment(
        self,
        id: str,
        *,
        file: core.File,
        thumbnail: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attachment:
        """
        Parameters
        ----------
        id : str

        file : core.File
            See core.File for more documentation

        thumbnail : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attachment
            Attachment metadata

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attachments.upload_an_image_attachment(
            id="id",
        )
        """
        _response = self._raw_client.upload_an_image_attachment(
            id, file=file, thumbnail=thumbnail, request_options=request_options
        )
        return _response.data

    def delete_an_attachment(
        self, id: str, *, attachment_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : str

        attachment_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.attachments.delete_an_attachment(
            id="id",
            attachment_id="attachmentId",
        )
        """
        _response = self._raw_client.delete_an_attachment(
            id, attachment_id=attachment_id, request_options=request_options
        )
        return _response.data


class AsyncAttachmentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAttachmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAttachmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAttachmentsClient
        """
        return self._raw_client

    async def list_or_download_attachments(
        self,
        id: str,
        *,
        attachment_id: typing.Optional[str] = None,
        thumb: typing.Optional[GetApiNotesIdAttachmentsRequestThumb] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Attachment]:
        """
        Without `attachmentId`, lists all attachments. With `attachmentId`, returns the file.

        Parameters
        ----------
        id : str

        attachment_id : typing.Optional[str]

        thumb : typing.Optional[GetApiNotesIdAttachmentsRequestThumb]
            Set to "1" to return the thumbnail instead of the full image (requires attachmentId)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Attachment]
            Attachment list (without attachmentId) or file content (with attachmentId)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attachments.list_or_download_attachments(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_or_download_attachments(
            id, attachment_id=attachment_id, thumb=thumb, request_options=request_options
        )
        return _response.data

    async def upload_an_image_attachment(
        self,
        id: str,
        *,
        file: core.File,
        thumbnail: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Attachment:
        """
        Parameters
        ----------
        id : str

        file : core.File
            See core.File for more documentation

        thumbnail : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Attachment
            Attachment metadata

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attachments.upload_an_image_attachment(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_an_image_attachment(
            id, file=file, thumbnail=thumbnail, request_options=request_options
        )
        return _response.data

    async def delete_an_attachment(
        self, id: str, *, attachment_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> Success:
        """
        Parameters
        ----------
        id : str

        attachment_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.attachments.delete_an_attachment(
                id="id",
                attachment_id="attachmentId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_attachment(
            id, attachment_id=attachment_id, request_options=request_options
        )
        return _response.data
