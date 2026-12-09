

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAssetsClient, RawAssetsClient
from .types.upload_asset_response import UploadAssetResponse


OMIT = typing.cast(typing.Any, ...)


class AssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssetsClient
        """
        return self._raw_client

    def upload_asset(
        self,
        *,
        asset_data: core.File,
        file_created_at: dt.datetime,
        file_modified_at: dt.datetime,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadAssetResponse:
        """
        Parameters
        ----------
        asset_data : core.File
            See core.File for more documentation

        file_created_at : dt.datetime

        file_modified_at : dt.datetime

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadAssetResponse
            created

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.assets.upload_asset(
            file_created_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            file_modified_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.upload_asset(
            asset_data=asset_data,
            file_created_at=file_created_at,
            file_modified_at=file_modified_at,
            request_options=request_options,
        )
        return _response.data


class AsyncAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssetsClient
        """
        return self._raw_client

    async def upload_asset(
        self,
        *,
        asset_data: core.File,
        file_created_at: dt.datetime,
        file_modified_at: dt.datetime,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadAssetResponse:
        """
        Parameters
        ----------
        asset_data : core.File
            See core.File for more documentation

        file_created_at : dt.datetime

        file_modified_at : dt.datetime

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadAssetResponse
            created

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.assets.upload_asset(
                file_created_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                file_modified_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_asset(
            asset_data=asset_data,
            file_created_at=file_created_at,
            file_modified_at=file_modified_at,
            request_options=request_options,
        )
        return _response.data
