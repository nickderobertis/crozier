

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAssetsClient, RawAssetsClient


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

    def get_asset(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        transforms: typing.Optional[str] = None,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Image typed files can be dynamically resized and transformed to fit any need.

        Parameters
        ----------
        id : str
            The id of the file.

        key : typing.Optional[str]
            The key of the asset size configured in settings.

        transforms : typing.Optional[str]
            A JSON array of image transformations

        download : typing.Optional[bool]
            Download the asset to your computer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.assets.get_asset(
            id="id",
        )
        """
        _response = self._raw_client.get_asset(
            id, key=key, transforms=transforms, download=download, request_options=request_options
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

    async def get_asset(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        transforms: typing.Optional[str] = None,
        download: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Image typed files can be dynamically resized and transformed to fit any need.

        Parameters
        ----------
        id : str
            The id of the file.

        key : typing.Optional[str]
            The key of the asset size configured in settings.

        transforms : typing.Optional[str]
            A JSON array of image transformations

        download : typing.Optional[bool]
            Download the asset to your computer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.assets.get_asset(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset(
            id, key=key, transforms=transforms, download=download, request_options=request_options
        )
        return _response.data
