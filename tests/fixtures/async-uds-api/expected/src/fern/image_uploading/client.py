

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawImageUploadingClient, RawImageUploadingClient
from .types.post_image_upload_url_response import PostImageUploadUrlResponse


OMIT = typing.cast(typing.Any, ...)


class ImageUploadingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawImageUploadingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawImageUploadingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawImageUploadingClient
        """
        return self._raw_client

    def generate_image_upload_presigned_url(
        self, *, content_type: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostImageUploadUrlResponse:
        """
        Parameters
        ----------
        content_type : str
            Image file content type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostImageUploadUrlResponse
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.image_uploading.generate_image_upload_presigned_url(
            content_type="image/jpeg",
        )
        """
        _response = self._raw_client.generate_image_upload_presigned_url(
            content_type=content_type, request_options=request_options
        )
        return _response.data


class AsyncImageUploadingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawImageUploadingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawImageUploadingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawImageUploadingClient
        """
        return self._raw_client

    async def generate_image_upload_presigned_url(
        self, *, content_type: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostImageUploadUrlResponse:
        """
        Parameters
        ----------
        content_type : str
            Image file content type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostImageUploadUrlResponse
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.image_uploading.generate_image_upload_presigned_url(
                content_type="image/jpeg",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_image_upload_presigned_url(
            content_type=content_type, request_options=request_options
        )
        return _response.data
