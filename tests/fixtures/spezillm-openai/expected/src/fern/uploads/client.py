

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.upload import Upload
from ..types.upload_part import UploadPart
from .raw_client import AsyncRawUploadsClient, RawUploadsClient
from .types.create_upload_request_purpose import CreateUploadRequestPurpose


OMIT = typing.cast(typing.Any, ...)


class UploadsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUploadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUploadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUploadsClient
        """
        return self._raw_client

    def create_upload(
        self,
        *,
        filename: str,
        purpose: CreateUploadRequestPurpose,
        bytes: int,
        mime_type: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Upload:
        """
        Parameters
        ----------
        filename : str
            The name of the file to upload.

        purpose : CreateUploadRequestPurpose
            The intended purpose of the uploaded file.

            See the [documentation on File purposes](/docs/api-reference/files/create#files-create-purpose).

        bytes : int
            The number of bytes in the file you are uploading.

        mime_type : str
            The MIME type of the file.

            This must fall within the supported MIME types for your file purpose. See the supported MIME types for assistants and vision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            OK

        Examples
        --------
        from fern.uploads import CreateUploadRequestPurpose

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.create_upload(
            filename="filename",
            purpose=CreateUploadRequestPurpose.ASSISTANTS,
            bytes=1,
            mime_type="mime_type",
        )
        """
        _response = self._raw_client.create_upload(
            filename=filename, purpose=purpose, bytes=bytes, mime_type=mime_type, request_options=request_options
        )
        return _response.data

    def cancel_upload(self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Upload:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.cancel_upload(
            upload_id="upload_abc123",
        )
        """
        _response = self._raw_client.cancel_upload(upload_id, request_options=request_options)
        return _response.data

    def complete_upload(
        self,
        upload_id: str,
        *,
        part_ids: typing.Sequence[str],
        md5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Upload:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        part_ids : typing.Sequence[str]
            The ordered list of Part IDs.

        md5 : typing.Optional[str]
            The optional md5 checksum for the file contents to verify if the bytes uploaded matches what you expect.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.complete_upload(
            upload_id="upload_abc123",
            part_ids=["part_ids"],
        )
        """
        _response = self._raw_client.complete_upload(
            upload_id, part_ids=part_ids, md5=md5, request_options=request_options
        )
        return _response.data

    def add_upload_part(
        self, upload_id: str, *, data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadPart:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadPart
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.add_upload_part(
            upload_id="upload_abc123",
        )
        """
        _response = self._raw_client.add_upload_part(upload_id, data=data, request_options=request_options)
        return _response.data


class AsyncUploadsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUploadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUploadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUploadsClient
        """
        return self._raw_client

    async def create_upload(
        self,
        *,
        filename: str,
        purpose: CreateUploadRequestPurpose,
        bytes: int,
        mime_type: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Upload:
        """
        Parameters
        ----------
        filename : str
            The name of the file to upload.

        purpose : CreateUploadRequestPurpose
            The intended purpose of the uploaded file.

            See the [documentation on File purposes](/docs/api-reference/files/create#files-create-purpose).

        bytes : int
            The number of bytes in the file you are uploading.

        mime_type : str
            The MIME type of the file.

            This must fall within the supported MIME types for your file purpose. See the supported MIME types for assistants and vision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            OK

        Examples
        --------
        import asyncio

        from fern.uploads import CreateUploadRequestPurpose

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.create_upload(
                filename="filename",
                purpose=CreateUploadRequestPurpose.ASSISTANTS,
                bytes=1,
                mime_type="mime_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_upload(
            filename=filename, purpose=purpose, bytes=bytes, mime_type=mime_type, request_options=request_options
        )
        return _response.data

    async def cancel_upload(self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Upload:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.cancel_upload(
                upload_id="upload_abc123",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_upload(upload_id, request_options=request_options)
        return _response.data

    async def complete_upload(
        self,
        upload_id: str,
        *,
        part_ids: typing.Sequence[str],
        md5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Upload:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        part_ids : typing.Sequence[str]
            The ordered list of Part IDs.

        md5 : typing.Optional[str]
            The optional md5 checksum for the file contents to verify if the bytes uploaded matches what you expect.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.complete_upload(
                upload_id="upload_abc123",
                part_ids=["part_ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.complete_upload(
            upload_id, part_ids=part_ids, md5=md5, request_options=request_options
        )
        return _response.data

    async def add_upload_part(
        self, upload_id: str, *, data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> UploadPart:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadPart
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.add_upload_part(
                upload_id="upload_abc123",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_upload_part(upload_id, data=data, request_options=request_options)
        return _response.data
