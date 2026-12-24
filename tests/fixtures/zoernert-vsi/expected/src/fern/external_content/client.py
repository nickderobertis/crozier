

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawExternalContentClient, RawExternalContentClient
from .types.get_external_config_response import GetExternalConfigResponse
from .types.post_external_analyze_request_analysis_type import PostExternalAnalyzeRequestAnalysisType
from .types.post_external_analyze_request_sources_item import PostExternalAnalyzeRequestSourcesItem
from .types.post_external_analyze_response import PostExternalAnalyzeResponse
from .types.post_external_browse_request_extraction_type import PostExternalBrowseRequestExtractionType
from .types.post_external_browse_response import PostExternalBrowseResponse
from .types.post_external_search_request_provider import PostExternalSearchRequestProvider
from .types.post_external_search_response import PostExternalSearchResponse


OMIT = typing.cast(typing.Any, ...)


class ExternalContentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExternalContentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExternalContentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExternalContentClient
        """
        return self._raw_client

    def perform_web_search(
        self,
        *,
        query: str,
        max_results: typing.Optional[int] = OMIT,
        provider: typing.Optional[PostExternalSearchRequestProvider] = OMIT,
        include_content: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostExternalSearchResponse:
        """
        Search the web for content using configured search providers

        Parameters
        ----------
        query : str
            Search query

        max_results : typing.Optional[int]
            Maximum number of results to return

        provider : typing.Optional[PostExternalSearchRequestProvider]
            Preferred search provider

        include_content : typing.Optional[bool]
            Whether to extract and include page content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExternalSearchResponse
            Search results

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.external_content.perform_web_search(
            query="artificial intelligence trends 2024",
        )
        """
        _response = self._raw_client.perform_web_search(
            query=query,
            max_results=max_results,
            provider=provider,
            include_content=include_content,
            request_options=request_options,
        )
        return _response.data

    def browse_and_extract_content_from_a_url(
        self,
        *,
        url: str,
        extraction_type: typing.Optional[PostExternalBrowseRequestExtractionType] = OMIT,
        include_metadata: typing.Optional[bool] = OMIT,
        wait_for_js: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostExternalBrowseResponse:
        """
        Load a webpage and extract its content using AI-powered analysis

        Parameters
        ----------
        url : str
            URL to browse and extract content from

        extraction_type : typing.Optional[PostExternalBrowseRequestExtractionType]
            Type of content extraction to perform

        include_metadata : typing.Optional[bool]
            Whether to include page metadata

        wait_for_js : typing.Optional[bool]
            Whether to wait for JavaScript execution

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExternalBrowseResponse
            Extracted content

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.external_content.browse_and_extract_content_from_a_url(
            url="https://example.com/article",
        )
        """
        _response = self._raw_client.browse_and_extract_content_from_a_url(
            url=url,
            extraction_type=extraction_type,
            include_metadata=include_metadata,
            wait_for_js=wait_for_js,
            request_options=request_options,
        )
        return _response.data

    def analyze_external_content(
        self,
        *,
        sources: typing.Sequence[PostExternalAnalyzeRequestSourcesItem],
        analysis_type: typing.Optional[PostExternalAnalyzeRequestAnalysisType] = OMIT,
        max_sources: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostExternalAnalyzeResponse:
        """
        Perform comprehensive analysis on external web content

        Parameters
        ----------
        sources : typing.Sequence[PostExternalAnalyzeRequestSourcesItem]
            List of URLs or search queries to analyze

        analysis_type : typing.Optional[PostExternalAnalyzeRequestAnalysisType]
            Type of analysis to perform

        max_sources : typing.Optional[int]
            Maximum number of sources to analyze

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExternalAnalyzeResponse
            Analysis results

        Examples
        --------
        from fern.external_content import (
            PostExternalAnalyzeRequestSourcesItemType,
            PostExternalAnalyzeRequestSourcesItemTypeType,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.external_content.analyze_external_content(
            sources=[
                "https://example.com/article1",
                PostExternalAnalyzeRequestSourcesItemType(
                    type=PostExternalAnalyzeRequestSourcesItemTypeType.SEARCH,
                    value="machine learning 2024",
                ),
            ],
        )
        """
        _response = self._raw_client.analyze_external_content(
            sources=sources, analysis_type=analysis_type, max_sources=max_sources, request_options=request_options
        )
        return _response.data

    def get_external_content_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetExternalConfigResponse:
        """
        Retrieve current external content service configuration and status

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExternalConfigResponse
            Configuration information

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.external_content.get_external_content_configuration()
        """
        _response = self._raw_client.get_external_content_configuration(request_options=request_options)
        return _response.data


class AsyncExternalContentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExternalContentClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExternalContentClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExternalContentClient
        """
        return self._raw_client

    async def perform_web_search(
        self,
        *,
        query: str,
        max_results: typing.Optional[int] = OMIT,
        provider: typing.Optional[PostExternalSearchRequestProvider] = OMIT,
        include_content: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostExternalSearchResponse:
        """
        Search the web for content using configured search providers

        Parameters
        ----------
        query : str
            Search query

        max_results : typing.Optional[int]
            Maximum number of results to return

        provider : typing.Optional[PostExternalSearchRequestProvider]
            Preferred search provider

        include_content : typing.Optional[bool]
            Whether to extract and include page content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExternalSearchResponse
            Search results

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_content.perform_web_search(
                query="artificial intelligence trends 2024",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.perform_web_search(
            query=query,
            max_results=max_results,
            provider=provider,
            include_content=include_content,
            request_options=request_options,
        )
        return _response.data

    async def browse_and_extract_content_from_a_url(
        self,
        *,
        url: str,
        extraction_type: typing.Optional[PostExternalBrowseRequestExtractionType] = OMIT,
        include_metadata: typing.Optional[bool] = OMIT,
        wait_for_js: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostExternalBrowseResponse:
        """
        Load a webpage and extract its content using AI-powered analysis

        Parameters
        ----------
        url : str
            URL to browse and extract content from

        extraction_type : typing.Optional[PostExternalBrowseRequestExtractionType]
            Type of content extraction to perform

        include_metadata : typing.Optional[bool]
            Whether to include page metadata

        wait_for_js : typing.Optional[bool]
            Whether to wait for JavaScript execution

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExternalBrowseResponse
            Extracted content

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_content.browse_and_extract_content_from_a_url(
                url="https://example.com/article",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.browse_and_extract_content_from_a_url(
            url=url,
            extraction_type=extraction_type,
            include_metadata=include_metadata,
            wait_for_js=wait_for_js,
            request_options=request_options,
        )
        return _response.data

    async def analyze_external_content(
        self,
        *,
        sources: typing.Sequence[PostExternalAnalyzeRequestSourcesItem],
        analysis_type: typing.Optional[PostExternalAnalyzeRequestAnalysisType] = OMIT,
        max_sources: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostExternalAnalyzeResponse:
        """
        Perform comprehensive analysis on external web content

        Parameters
        ----------
        sources : typing.Sequence[PostExternalAnalyzeRequestSourcesItem]
            List of URLs or search queries to analyze

        analysis_type : typing.Optional[PostExternalAnalyzeRequestAnalysisType]
            Type of analysis to perform

        max_sources : typing.Optional[int]
            Maximum number of sources to analyze

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostExternalAnalyzeResponse
            Analysis results

        Examples
        --------
        import asyncio

        from fern.external_content import (
            PostExternalAnalyzeRequestSourcesItemType,
            PostExternalAnalyzeRequestSourcesItemTypeType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_content.analyze_external_content(
                sources=[
                    "https://example.com/article1",
                    PostExternalAnalyzeRequestSourcesItemType(
                        type=PostExternalAnalyzeRequestSourcesItemTypeType.SEARCH,
                        value="machine learning 2024",
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.analyze_external_content(
            sources=sources, analysis_type=analysis_type, max_sources=max_sources, request_options=request_options
        )
        return _response.data

    async def get_external_content_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetExternalConfigResponse:
        """
        Retrieve current external content service configuration and status

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetExternalConfigResponse
            Configuration information

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_content.get_external_content_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_external_content_configuration(request_options=request_options)
        return _response.data
