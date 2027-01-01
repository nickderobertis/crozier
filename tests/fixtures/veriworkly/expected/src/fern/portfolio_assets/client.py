

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.null_data_response import NullDataResponse
from ..types.portfolio_asset_complete_response import PortfolioAssetCompleteResponse
from ..types.portfolio_asset_upload_response import PortfolioAssetUploadResponse
from .raw_client import AsyncRawPortfolioAssetsClient, RawPortfolioAssetsClient
from .types.portfolio_asset_upload_request_kind import PortfolioAssetUploadRequestKind
from .types.portfolio_asset_upload_request_mime_type import PortfolioAssetUploadRequestMimeType


OMIT = typing.cast(typing.Any, ...)


class PortfolioAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPortfolioAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPortfolioAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPortfolioAssetsClient
        """
        return self._raw_client

    def create_portfolio_asset_upload_url(
        self,
        *,
        kind: PortfolioAssetUploadRequestKind,
        mime_type: PortfolioAssetUploadRequestMimeType,
        size_bytes: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioAssetUploadResponse:
        """
        Issues a presigned Cloudflare R2 PUT URL (10-minute expiry) for a JPG, PNG, or WebP image up
        to 5MB. Upload the file directly to `uploadUrl` with a matching Content-Type/Content-Length,
        then call `POST /portfolio-assets/complete` to verify and activate it. Session-authenticated
        only.

        Parameters
        ----------
        kind : PortfolioAssetUploadRequestKind

        mime_type : PortfolioAssetUploadRequestMimeType

        size_bytes : int
            Must be greater than 0 and no more than 5 MB.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioAssetUploadResponse
            Upload URL created successfully

        Examples
        --------
        from fern.portfolio_assets import (
            PortfolioAssetUploadRequestKind,
            PortfolioAssetUploadRequestMimeType,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolio_assets.create_portfolio_asset_upload_url(
            kind=PortfolioAssetUploadRequestKind.AVATAR,
            mime_type=PortfolioAssetUploadRequestMimeType.IMAGE_PNG,
            size_bytes=204800,
        )
        """
        _response = self._raw_client.create_portfolio_asset_upload_url(
            kind=kind, mime_type=mime_type, size_bytes=size_bytes, request_options=request_options
        )
        return _response.data

    def complete_portfolio_asset_upload(
        self,
        *,
        asset_id: str,
        checksum: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioAssetCompleteResponse:
        """
        Verifies an uploaded asset with a server-side HEAD request against R2 (confirming size,
        content type, and optional checksum match what was declared) and marks it `READY` so it can
        be referenced from a portfolio. Session-authenticated only.

        Parameters
        ----------
        asset_id : str

        checksum : typing.Optional[str]
            Optional ETag to verify against the uploaded object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioAssetCompleteResponse
            Asset completed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolio_assets.complete_portfolio_asset_upload(
            asset_id="assetId",
        )
        """
        _response = self._raw_client.complete_portfolio_asset_upload(
            asset_id=asset_id, checksum=checksum, request_options=request_options
        )
        return _response.data

    def delete_portfolio_asset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NullDataResponse:
        """
        Deletes the R2 object and its metadata row. `data` is `null` on success.
        Session-authenticated only.

        This does not rewrite any portfolio that still references the asset — remove the reference
        and save the draft first, or publishing will fail with `400`.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            Asset deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.portfolio_assets.delete_portfolio_asset(
            id="id",
        )
        """
        _response = self._raw_client.delete_portfolio_asset(id, request_options=request_options)
        return _response.data


class AsyncPortfolioAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPortfolioAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPortfolioAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPortfolioAssetsClient
        """
        return self._raw_client

    async def create_portfolio_asset_upload_url(
        self,
        *,
        kind: PortfolioAssetUploadRequestKind,
        mime_type: PortfolioAssetUploadRequestMimeType,
        size_bytes: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioAssetUploadResponse:
        """
        Issues a presigned Cloudflare R2 PUT URL (10-minute expiry) for a JPG, PNG, or WebP image up
        to 5MB. Upload the file directly to `uploadUrl` with a matching Content-Type/Content-Length,
        then call `POST /portfolio-assets/complete` to verify and activate it. Session-authenticated
        only.

        Parameters
        ----------
        kind : PortfolioAssetUploadRequestKind

        mime_type : PortfolioAssetUploadRequestMimeType

        size_bytes : int
            Must be greater than 0 and no more than 5 MB.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioAssetUploadResponse
            Upload URL created successfully

        Examples
        --------
        import asyncio

        from fern.portfolio_assets import (
            PortfolioAssetUploadRequestKind,
            PortfolioAssetUploadRequestMimeType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolio_assets.create_portfolio_asset_upload_url(
                kind=PortfolioAssetUploadRequestKind.AVATAR,
                mime_type=PortfolioAssetUploadRequestMimeType.IMAGE_PNG,
                size_bytes=204800,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_portfolio_asset_upload_url(
            kind=kind, mime_type=mime_type, size_bytes=size_bytes, request_options=request_options
        )
        return _response.data

    async def complete_portfolio_asset_upload(
        self,
        *,
        asset_id: str,
        checksum: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortfolioAssetCompleteResponse:
        """
        Verifies an uploaded asset with a server-side HEAD request against R2 (confirming size,
        content type, and optional checksum match what was declared) and marks it `READY` so it can
        be referenced from a portfolio. Session-authenticated only.

        Parameters
        ----------
        asset_id : str

        checksum : typing.Optional[str]
            Optional ETag to verify against the uploaded object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortfolioAssetCompleteResponse
            Asset completed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolio_assets.complete_portfolio_asset_upload(
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.complete_portfolio_asset_upload(
            asset_id=asset_id, checksum=checksum, request_options=request_options
        )
        return _response.data

    async def delete_portfolio_asset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NullDataResponse:
        """
        Deletes the R2 object and its metadata row. `data` is `null` on success.
        Session-authenticated only.

        This does not rewrite any portfolio that still references the asset — remove the reference
        and save the draft first, or publishing will fail with `400`.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NullDataResponse
            Asset deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.portfolio_assets.delete_portfolio_asset(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_portfolio_asset(id, request_options=request_options)
        return _response.data
