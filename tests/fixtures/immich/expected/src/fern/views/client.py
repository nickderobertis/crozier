

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_response_dto import AssetResponseDto
from .raw_client import AsyncRawViewsClient, RawViewsClient


class ViewsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawViewsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawViewsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawViewsClient
        """
        return self._raw_client

    def get_assets_by_original_path(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetResponseDto]:
        """
        Retrieve assets that are children of a specific folder.

        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.views.get_assets_by_original_path(
            path="path",
        )
        """
        _response = self._raw_client.get_assets_by_original_path(path=path, request_options=request_options)
        return _response.data

    def get_unique_original_paths(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Retrieve a list of unique folder paths from asset original paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.views.get_unique_original_paths()
        """
        _response = self._raw_client.get_unique_original_paths(request_options=request_options)
        return _response.data


class AsyncViewsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawViewsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawViewsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawViewsClient
        """
        return self._raw_client

    async def get_assets_by_original_path(
        self, *, path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetResponseDto]:
        """
        Retrieve assets that are children of a specific folder.

        Parameters
        ----------
        path : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.views.get_assets_by_original_path(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_assets_by_original_path(path=path, request_options=request_options)
        return _response.data

    async def get_unique_original_paths(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Retrieve a list of unique folder paths from asset original paths.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.views.get_unique_original_paths()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_unique_original_paths(request_options=request_options)
        return _response.data
