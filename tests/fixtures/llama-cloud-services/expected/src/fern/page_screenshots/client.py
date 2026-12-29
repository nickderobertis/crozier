

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page_screenshot_metadata import PageScreenshotMetadata
from ..types.presigned_url import PresignedUrl
from .raw_client import AsyncRawPageScreenshotsClient, RawPageScreenshotsClient


class PageScreenshotsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPageScreenshotsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPageScreenshotsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPageScreenshotsClient
        """
        return self._raw_client

    def list_file_page_screenshots(
        self,
        id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PageScreenshotMetadata]:
        """
        List metadata for all screenshots of pages from a file.

        Parameters
        ----------
        id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PageScreenshotMetadata]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.page_screenshots.list_file_page_screenshots(
            id="id",
        )
        """
        _response = self._raw_client.list_file_page_screenshots(
            id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def get_file_page_screenshot(
        self,
        id: str,
        page_index: int,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get screenshot of a page from a file.

        Parameters
        ----------
        id : str

        page_index : int

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.page_screenshots.get_file_page_screenshot(
            id="id",
            page_index=1,
        )
        """
        _response = self._raw_client.get_file_page_screenshot(
            id, page_index, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def generate_file_page_screenshot_presigned_url(
        self,
        id: str,
        page_index: int,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresignedUrl:
        """
        Returns a presigned url to read a page screenshot.

        The presigned url is valid for a limited time period, after which it will expire.
        Be careful on accidental exposure of the presigned url, as it may allow unauthorized access to the file before the expiration.

        Parameters
        ----------
        id : str

        page_index : int

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresignedUrl
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.page_screenshots.generate_file_page_screenshot_presigned_url(
            id="id",
            page_index=1,
        )
        """
        _response = self._raw_client.generate_file_page_screenshot_presigned_url(
            id, page_index, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data


class AsyncPageScreenshotsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPageScreenshotsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPageScreenshotsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPageScreenshotsClient
        """
        return self._raw_client

    async def list_file_page_screenshots(
        self,
        id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PageScreenshotMetadata]:
        """
        List metadata for all screenshots of pages from a file.

        Parameters
        ----------
        id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PageScreenshotMetadata]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.page_screenshots.list_file_page_screenshots(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_file_page_screenshots(
            id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def get_file_page_screenshot(
        self,
        id: str,
        page_index: int,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get screenshot of a page from a file.

        Parameters
        ----------
        id : str

        page_index : int

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.page_screenshots.get_file_page_screenshot(
                id="id",
                page_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file_page_screenshot(
            id, page_index, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def generate_file_page_screenshot_presigned_url(
        self,
        id: str,
        page_index: int,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresignedUrl:
        """
        Returns a presigned url to read a page screenshot.

        The presigned url is valid for a limited time period, after which it will expire.
        Be careful on accidental exposure of the presigned url, as it may allow unauthorized access to the file before the expiration.

        Parameters
        ----------
        id : str

        page_index : int

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PresignedUrl
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.page_screenshots.generate_file_page_screenshot_presigned_url(
                id="id",
                page_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_file_page_screenshot_presigned_url(
            id, page_index, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data
