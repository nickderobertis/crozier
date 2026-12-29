

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.llama_parse_crop_box import LlamaParseCropBox
from ..types.llama_parse_input_options import LlamaParseInputOptions
from ..types.llama_parse_output_options import LlamaParseOutputOptions
from ..types.llama_parse_page_ranges import LlamaParsePageRanges
from ..types.llama_parse_processing_control import LlamaParseProcessingControl
from ..types.llama_parse_tier_options import LlamaParseTierOptions
from ..types.llama_parse_webhook_configuration import LlamaParseWebhookConfiguration
from ..types.markdown_result import MarkdownResult
from ..types.parsing_job import ParsingJob
from ..types.structured_result import StructuredResult
from ..types.text_result import TextResult
from .raw_client import AsyncRawAlphaClient, RawAlphaClient


OMIT = typing.cast(typing.Any, ...)


class AlphaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAlphaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAlphaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAlphaClient
        """
        return self._raw_client

    def upload_file_multipart(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParsingJob:
        """
        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsingJob
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.alpha.upload_file_multipart()
        """
        _response = self._raw_client.upload_file_multipart(
            project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def upload_file_by_id(
        self,
        *,
        parse_options: LlamaParseTierOptions,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        client_name: typing.Optional[str] = OMIT,
        webhook_configurations: typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]] = OMIT,
        input_options: typing.Optional[LlamaParseInputOptions] = OMIT,
        crop_box: typing.Optional[LlamaParseCropBox] = OMIT,
        page_ranges: typing.Optional[LlamaParsePageRanges] = OMIT,
        disable_cache: typing.Optional[bool] = OMIT,
        output_options: typing.Optional[LlamaParseOutputOptions] = OMIT,
        processing_control: typing.Optional[LlamaParseProcessingControl] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParsingJob:
        """
        Parse an already uploaded file by file ID.

        Parameters
        ----------
        parse_options : LlamaParseTierOptions
            Parsing tier and related configuration options

        file_id : str
            ID of an existing file in the project to parse

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        client_name : typing.Optional[str]
            Name of the client making the parsing request

        webhook_configurations : typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]]
            List of webhook configurations for notifications

        input_options : typing.Optional[LlamaParseInputOptions]
            Input format-specific parsing options

        crop_box : typing.Optional[LlamaParseCropBox]
            Document crop box boundaries

        page_ranges : typing.Optional[LlamaParsePageRanges]
            Page range selection options

        disable_cache : typing.Optional[bool]
            Whether to disable caching for this parsing job

        output_options : typing.Optional[LlamaParseOutputOptions]
            Output format and styling options

        processing_control : typing.Optional[LlamaParseProcessingControl]
            Job processing control and failure handling

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsingJob
            Successful Response

        Examples
        --------
        from fern import FernApi, LlamaParseTierOptions, TierName

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.alpha.upload_file_by_id(
            parse_options=LlamaParseTierOptions(
                tier=TierName.FAST,
            ),
            file_id="file_id",
        )
        """
        _response = self._raw_client.upload_file_by_id(
            parse_options=parse_options,
            file_id=file_id,
            project_id=project_id,
            organization_id=organization_id,
            client_name=client_name,
            webhook_configurations=webhook_configurations,
            input_options=input_options,
            crop_box=crop_box,
            page_ranges=page_ranges,
            disable_cache=disable_cache,
            output_options=output_options,
            processing_control=processing_control,
            request_options=request_options,
        )
        return _response.data

    def upload_file_by_url(
        self,
        *,
        parse_options: LlamaParseTierOptions,
        source_url: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        client_name: typing.Optional[str] = OMIT,
        webhook_configurations: typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]] = OMIT,
        input_options: typing.Optional[LlamaParseInputOptions] = OMIT,
        crop_box: typing.Optional[LlamaParseCropBox] = OMIT,
        page_ranges: typing.Optional[LlamaParsePageRanges] = OMIT,
        disable_cache: typing.Optional[bool] = OMIT,
        output_options: typing.Optional[LlamaParseOutputOptions] = OMIT,
        processing_control: typing.Optional[LlamaParseProcessingControl] = OMIT,
        http_proxy: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParsingJob:
        """
        Parse a document from a URL.

        Parameters
        ----------
        parse_options : LlamaParseTierOptions
            Parsing tier and related configuration options

        source_url : str
            Source URL to fetch document from

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        client_name : typing.Optional[str]
            Name of the client making the parsing request

        webhook_configurations : typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]]
            List of webhook configurations for notifications

        input_options : typing.Optional[LlamaParseInputOptions]
            Input format-specific parsing options

        crop_box : typing.Optional[LlamaParseCropBox]
            Document crop box boundaries

        page_ranges : typing.Optional[LlamaParsePageRanges]
            Page range selection options

        disable_cache : typing.Optional[bool]
            Whether to disable caching for this parsing job

        output_options : typing.Optional[LlamaParseOutputOptions]
            Output format and styling options

        processing_control : typing.Optional[LlamaParseProcessingControl]
            Job processing control and failure handling

        http_proxy : typing.Optional[str]
            HTTP proxy URL for network requests

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsingJob
            Successful Response

        Examples
        --------
        from fern import FernApi, LlamaParseTierOptions, TierName

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.alpha.upload_file_by_url(
            parse_options=LlamaParseTierOptions(
                tier=TierName.FAST,
            ),
            source_url="source_url",
        )
        """
        _response = self._raw_client.upload_file_by_url(
            parse_options=parse_options,
            source_url=source_url,
            project_id=project_id,
            organization_id=organization_id,
            client_name=client_name,
            webhook_configurations=webhook_configurations,
            input_options=input_options,
            crop_box=crop_box,
            page_ranges=page_ranges,
            disable_cache=disable_cache,
            output_options=output_options,
            processing_control=processing_control,
            http_proxy=http_proxy,
            request_options=request_options,
        )
        return _response.data

    def get_markdown_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarkdownResult:
        """
        Get a job's markdown result by id

        Parameters
        ----------
        job_id : str

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarkdownResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.alpha.get_markdown_template(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_markdown_template(
            job_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def get_text_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextResult:
        """
        Get a job's text result by id

        Parameters
        ----------
        job_id : str

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.alpha.get_text_template(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_text_template(
            job_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    def get_structured_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StructuredResult:
        """
        Get a job's structured result by id

        Parameters
        ----------
        job_id : str

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StructuredResult
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.alpha.get_structured_template(
            job_id="job_id",
        )
        """
        _response = self._raw_client.get_structured_template(
            job_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data


class AsyncAlphaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAlphaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAlphaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAlphaClient
        """
        return self._raw_client

    async def upload_file_multipart(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParsingJob:
        """
        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsingJob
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
            await client.alpha.upload_file_multipart()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file_multipart(
            project_id=project_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def upload_file_by_id(
        self,
        *,
        parse_options: LlamaParseTierOptions,
        file_id: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        client_name: typing.Optional[str] = OMIT,
        webhook_configurations: typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]] = OMIT,
        input_options: typing.Optional[LlamaParseInputOptions] = OMIT,
        crop_box: typing.Optional[LlamaParseCropBox] = OMIT,
        page_ranges: typing.Optional[LlamaParsePageRanges] = OMIT,
        disable_cache: typing.Optional[bool] = OMIT,
        output_options: typing.Optional[LlamaParseOutputOptions] = OMIT,
        processing_control: typing.Optional[LlamaParseProcessingControl] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParsingJob:
        """
        Parse an already uploaded file by file ID.

        Parameters
        ----------
        parse_options : LlamaParseTierOptions
            Parsing tier and related configuration options

        file_id : str
            ID of an existing file in the project to parse

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        client_name : typing.Optional[str]
            Name of the client making the parsing request

        webhook_configurations : typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]]
            List of webhook configurations for notifications

        input_options : typing.Optional[LlamaParseInputOptions]
            Input format-specific parsing options

        crop_box : typing.Optional[LlamaParseCropBox]
            Document crop box boundaries

        page_ranges : typing.Optional[LlamaParsePageRanges]
            Page range selection options

        disable_cache : typing.Optional[bool]
            Whether to disable caching for this parsing job

        output_options : typing.Optional[LlamaParseOutputOptions]
            Output format and styling options

        processing_control : typing.Optional[LlamaParseProcessingControl]
            Job processing control and failure handling

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsingJob
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LlamaParseTierOptions, TierName

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.alpha.upload_file_by_id(
                parse_options=LlamaParseTierOptions(
                    tier=TierName.FAST,
                ),
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file_by_id(
            parse_options=parse_options,
            file_id=file_id,
            project_id=project_id,
            organization_id=organization_id,
            client_name=client_name,
            webhook_configurations=webhook_configurations,
            input_options=input_options,
            crop_box=crop_box,
            page_ranges=page_ranges,
            disable_cache=disable_cache,
            output_options=output_options,
            processing_control=processing_control,
            request_options=request_options,
        )
        return _response.data

    async def upload_file_by_url(
        self,
        *,
        parse_options: LlamaParseTierOptions,
        source_url: str,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        client_name: typing.Optional[str] = OMIT,
        webhook_configurations: typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]] = OMIT,
        input_options: typing.Optional[LlamaParseInputOptions] = OMIT,
        crop_box: typing.Optional[LlamaParseCropBox] = OMIT,
        page_ranges: typing.Optional[LlamaParsePageRanges] = OMIT,
        disable_cache: typing.Optional[bool] = OMIT,
        output_options: typing.Optional[LlamaParseOutputOptions] = OMIT,
        processing_control: typing.Optional[LlamaParseProcessingControl] = OMIT,
        http_proxy: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ParsingJob:
        """
        Parse a document from a URL.

        Parameters
        ----------
        parse_options : LlamaParseTierOptions
            Parsing tier and related configuration options

        source_url : str
            Source URL to fetch document from

        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        client_name : typing.Optional[str]
            Name of the client making the parsing request

        webhook_configurations : typing.Optional[typing.Sequence[LlamaParseWebhookConfiguration]]
            List of webhook configurations for notifications

        input_options : typing.Optional[LlamaParseInputOptions]
            Input format-specific parsing options

        crop_box : typing.Optional[LlamaParseCropBox]
            Document crop box boundaries

        page_ranges : typing.Optional[LlamaParsePageRanges]
            Page range selection options

        disable_cache : typing.Optional[bool]
            Whether to disable caching for this parsing job

        output_options : typing.Optional[LlamaParseOutputOptions]
            Output format and styling options

        processing_control : typing.Optional[LlamaParseProcessingControl]
            Job processing control and failure handling

        http_proxy : typing.Optional[str]
            HTTP proxy URL for network requests

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ParsingJob
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LlamaParseTierOptions, TierName

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.alpha.upload_file_by_url(
                parse_options=LlamaParseTierOptions(
                    tier=TierName.FAST,
                ),
                source_url="source_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file_by_url(
            parse_options=parse_options,
            source_url=source_url,
            project_id=project_id,
            organization_id=organization_id,
            client_name=client_name,
            webhook_configurations=webhook_configurations,
            input_options=input_options,
            crop_box=crop_box,
            page_ranges=page_ranges,
            disable_cache=disable_cache,
            output_options=output_options,
            processing_control=processing_control,
            http_proxy=http_proxy,
            request_options=request_options,
        )
        return _response.data

    async def get_markdown_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarkdownResult:
        """
        Get a job's markdown result by id

        Parameters
        ----------
        job_id : str

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarkdownResult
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
            await client.alpha.get_markdown_template(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_markdown_template(
            job_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def get_text_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextResult:
        """
        Get a job's text result by id

        Parameters
        ----------
        job_id : str

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextResult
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
            await client.alpha.get_text_template(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_text_template(
            job_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data

    async def get_structured_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StructuredResult:
        """
        Get a job's structured result by id

        Parameters
        ----------
        job_id : str

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StructuredResult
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
            await client.alpha.get_structured_template(
                job_id="job_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_structured_template(
            job_id, organization_id=organization_id, request_options=request_options
        )
        return _response.data
