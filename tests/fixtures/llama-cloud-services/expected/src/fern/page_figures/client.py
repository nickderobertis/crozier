

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page_figure_metadata import PageFigureMetadata
from ..types.presigned_url import PresignedUrl
from .raw_client import AsyncRawPageFiguresClient, RawPageFiguresClient


class PageFiguresClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPageFiguresClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPageFiguresClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPageFiguresClient
        """
        return self._raw_client

    def list_file_pages_figures(
        self,
        id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PageFigureMetadata]:
        """
        List metadata for all figures from all pages of a file.

        Parameters
        ----------
        id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PageFigureMetadata]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.page_figures.list_file_pages_figures(
            id="id",
        )
        """
        _response = self._raw_client.list_file_pages_figures(
            id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def list_file_page_figures(
        self,
        id: str,
        page_index: int,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PageFigureMetadata]:
        """
        List metadata for figures from a specific page of a file.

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
        typing.List[PageFigureMetadata]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.page_figures.list_file_page_figures(
            id="id",
            page_index=1,
        )
        """
        _response = self._raw_client.list_file_page_figures(
            id, page_index, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def get_file_page_figure(
        self,
        id: str,
        page_index: int,
        figure_name: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get a specific figure from a page of a file.

        Parameters
        ----------
        id : str

        page_index : int

        figure_name : str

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
        client.page_figures.get_file_page_figure(
            id="id",
            page_index=1,
            figure_name="figure_name",
        )
        """
        _response = self._raw_client.get_file_page_figure(
            id,
            page_index,
            figure_name,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    def generate_file_page_figure_presigned_url(
        self,
        id: str,
        page_index: int,
        figure_name: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresignedUrl:
        """
        Returns a presigned url to read a page figure.

        The presigned url is valid for a limited time period, after which it will expire.
        Be careful on accidental exposure of the presigned url, as it may allow unauthorized access to the file before the expiration.

        Parameters
        ----------
        id : str

        page_index : int

        figure_name : str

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
        client.page_figures.generate_file_page_figure_presigned_url(
            id="id",
            page_index=1,
            figure_name="figure_name",
        )
        """
        _response = self._raw_client.generate_file_page_figure_presigned_url(
            id,
            page_index,
            figure_name,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data


class AsyncPageFiguresClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPageFiguresClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPageFiguresClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPageFiguresClient
        """
        return self._raw_client

    async def list_file_pages_figures(
        self,
        id: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PageFigureMetadata]:
        """
        List metadata for all figures from all pages of a file.

        Parameters
        ----------
        id : str

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PageFigureMetadata]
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
            await client.page_figures.list_file_pages_figures(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_file_pages_figures(
            id, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def list_file_page_figures(
        self,
        id: str,
        page_index: int,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PageFigureMetadata]:
        """
        List metadata for figures from a specific page of a file.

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
        typing.List[PageFigureMetadata]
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
            await client.page_figures.list_file_page_figures(
                id="id",
                page_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_file_page_figures(
            id, page_index, project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def get_file_page_figure(
        self,
        id: str,
        page_index: int,
        figure_name: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Get a specific figure from a page of a file.

        Parameters
        ----------
        id : str

        page_index : int

        figure_name : str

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
            await client.page_figures.get_file_page_figure(
                id="id",
                page_index=1,
                figure_name="figure_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file_page_figure(
            id,
            page_index,
            figure_name,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data

    async def generate_file_page_figure_presigned_url(
        self,
        id: str,
        page_index: int,
        figure_name: str,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PresignedUrl:
        """
        Returns a presigned url to read a page figure.

        The presigned url is valid for a limited time period, after which it will expire.
        Be careful on accidental exposure of the presigned url, as it may allow unauthorized access to the file before the expiration.

        Parameters
        ----------
        id : str

        page_index : int

        figure_name : str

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
            await client.page_figures.generate_file_page_figure_presigned_url(
                id="id",
                page_index=1,
                figure_name="figure_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_file_page_figure_presigned_url(
            id,
            page_index,
            figure_name,
            project_id=project_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return _response.data
