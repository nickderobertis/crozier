

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_file_response_dto import AssetFileResponseDto
from ..types.asset_file_type import AssetFileType
from .raw_client import AsyncRawAssetFilesClient, RawAssetFilesClient


class AssetFilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssetFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssetFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssetFilesClient
        """
        return self._raw_client

    def search_asset_files(
        self,
        *,
        asset_id: str,
        is_edited: typing.Optional[bool] = None,
        is_progressive: typing.Optional[bool] = None,
        is_transparent: typing.Optional[bool] = None,
        type: typing.Optional[AssetFileType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AssetFileResponseDto]:
        """
        Returns all matching asset files.

        Parameters
        ----------
        asset_id : str
            Asset ID to filter files by

        is_edited : typing.Optional[bool]
            The file was generated from an edit

        is_progressive : typing.Optional[bool]
            The file is a progressively encoded JPEG

        is_transparent : typing.Optional[bool]
            The file is transparent

        type : typing.Optional[AssetFileType]
            Filter by type of file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetFileResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.asset_files.search_asset_files(
            asset_id="assetId",
        )
        """
        _response = self._raw_client.search_asset_files(
            asset_id=asset_id,
            is_edited=is_edited,
            is_progressive=is_progressive,
            is_transparent=is_transparent,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def get_asset_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetFileResponseDto:
        """
        Returns metadata about a specific asset file.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetFileResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.asset_files.get_asset_file(
            id="id",
        )
        """
        _response = self._raw_client.get_asset_file(id, request_options=request_options)
        return _response.data

    def delete_asset_file(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a file and remove it from the database.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.asset_files.delete_asset_file(
            id="id",
        )
        """
        _response = self._raw_client.delete_asset_file(id, request_options=request_options)
        return _response.data

    def download_asset_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Serve the contents of a specific asset file.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.download_asset_file(id, request_options=request_options) as r:
            yield from r.data


class AsyncAssetFilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssetFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssetFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssetFilesClient
        """
        return self._raw_client

    async def search_asset_files(
        self,
        *,
        asset_id: str,
        is_edited: typing.Optional[bool] = None,
        is_progressive: typing.Optional[bool] = None,
        is_transparent: typing.Optional[bool] = None,
        type: typing.Optional[AssetFileType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AssetFileResponseDto]:
        """
        Returns all matching asset files.

        Parameters
        ----------
        asset_id : str
            Asset ID to filter files by

        is_edited : typing.Optional[bool]
            The file was generated from an edit

        is_progressive : typing.Optional[bool]
            The file is a progressively encoded JPEG

        is_transparent : typing.Optional[bool]
            The file is transparent

        type : typing.Optional[AssetFileType]
            Filter by type of file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetFileResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.asset_files.search_asset_files(
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_asset_files(
            asset_id=asset_id,
            is_edited=is_edited,
            is_progressive=is_progressive,
            is_transparent=is_transparent,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def get_asset_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetFileResponseDto:
        """
        Returns metadata about a specific asset file.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetFileResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.asset_files.get_asset_file(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_file(id, request_options=request_options)
        return _response.data

    async def delete_asset_file(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a file and remove it from the database.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.asset_files.delete_asset_file(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_asset_file(id, request_options=request_options)
        return _response.data

    async def download_asset_file(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Serve the contents of a specific asset file.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.download_asset_file(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
