

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.media_v1create_upload_urls_response import MediaV1CreateUploadUrlsResponse
from ..types.media_v1upload_purpose import MediaV1UploadPurpose
from .raw_client import AsyncRawMediaserviceClient, RawMediaserviceClient


OMIT = typing.cast(typing.Any, ...)


class MediaserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMediaserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMediaserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMediaserviceClient
        """
        return self._raw_client

    def createuploadurls(
        self,
        *,
        purpose: MediaV1UploadPurpose,
        count: typing.Optional[int] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaV1CreateUploadUrlsResponse:
        """
        Returns N presigned POST targets for uploading images.

         The required scope depends on the purpose (see the server-side per-purpose config).

         Errors:
           - INVALID_ARGUMENT (400): unknown purpose, count out of [1,20], or unsupported content_type
           - UNAUTHENTICATED (401)
           - PERMISSION_DENIED (403)
           - INTERNAL (500)

        Parameters
        ----------
        purpose : MediaV1UploadPurpose
            Must be a defined purpose other than UNSPECIFIED.

        count : typing.Optional[int]
            Number of presigned targets to issue. Allowed range: [1, 20].

        content_type : typing.Optional[str]
            Optional. MIME type of the uploaded file; must be in the list allowed for
             the purpose. Empty → any image/* is allowed and the object gets a .webp extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaV1CreateUploadUrlsResponse
            Success

        Examples
        --------
        from fern import FernApi, MediaV1UploadPurpose

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.mediaservice.createuploadurls(
            purpose=MediaV1UploadPurpose.UPLOAD_PURPOSE_UNSPECIFIED,
        )
        """
        _response = self._raw_client.createuploadurls(
            purpose=purpose, count=count, content_type=content_type, request_options=request_options
        )
        return _response.data


class AsyncMediaserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMediaserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMediaserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMediaserviceClient
        """
        return self._raw_client

    async def createuploadurls(
        self,
        *,
        purpose: MediaV1UploadPurpose,
        count: typing.Optional[int] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaV1CreateUploadUrlsResponse:
        """
        Returns N presigned POST targets for uploading images.

         The required scope depends on the purpose (see the server-side per-purpose config).

         Errors:
           - INVALID_ARGUMENT (400): unknown purpose, count out of [1,20], or unsupported content_type
           - UNAUTHENTICATED (401)
           - PERMISSION_DENIED (403)
           - INTERNAL (500)

        Parameters
        ----------
        purpose : MediaV1UploadPurpose
            Must be a defined purpose other than UNSPECIFIED.

        count : typing.Optional[int]
            Number of presigned targets to issue. Allowed range: [1, 20].

        content_type : typing.Optional[str]
            Optional. MIME type of the uploaded file; must be in the list allowed for
             the purpose. Empty → any image/* is allowed and the object gets a .webp extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaV1CreateUploadUrlsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MediaV1UploadPurpose

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.mediaservice.createuploadurls(
                purpose=MediaV1UploadPurpose.UPLOAD_PURPOSE_UNSPECIFIED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.createuploadurls(
            purpose=purpose, count=count, content_type=content_type, request_options=request_options
        )
        return _response.data
