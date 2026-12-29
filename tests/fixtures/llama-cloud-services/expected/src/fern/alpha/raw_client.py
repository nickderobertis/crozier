

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.http_validation_error import HttpValidationError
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAlphaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def upload_file_multipart(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ParsingJob]:
        """
        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ParsingJob]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2alpha1/parse/upload",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParsingJob,
                    parse_obj_as(
                        type_=ParsingJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ParsingJob]:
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
        HttpResponse[ParsingJob]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2alpha1/parse/",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "client_name": client_name,
                "parse_options": convert_and_respect_annotation_metadata(
                    object_=parse_options, annotation=LlamaParseTierOptions, direction="write"
                ),
                "webhook_configurations": convert_and_respect_annotation_metadata(
                    object_=webhook_configurations,
                    annotation=typing.Sequence[LlamaParseWebhookConfiguration],
                    direction="write",
                ),
                "input_options": convert_and_respect_annotation_metadata(
                    object_=input_options, annotation=LlamaParseInputOptions, direction="write"
                ),
                "crop_box": convert_and_respect_annotation_metadata(
                    object_=crop_box, annotation=LlamaParseCropBox, direction="write"
                ),
                "page_ranges": convert_and_respect_annotation_metadata(
                    object_=page_ranges, annotation=LlamaParsePageRanges, direction="write"
                ),
                "disable_cache": disable_cache,
                "output_options": convert_and_respect_annotation_metadata(
                    object_=output_options, annotation=LlamaParseOutputOptions, direction="write"
                ),
                "processing_control": convert_and_respect_annotation_metadata(
                    object_=processing_control, annotation=LlamaParseProcessingControl, direction="write"
                ),
                "file_id": file_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParsingJob,
                    parse_obj_as(
                        type_=ParsingJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ParsingJob]:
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
        HttpResponse[ParsingJob]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2alpha1/parse/url",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "client_name": client_name,
                "parse_options": convert_and_respect_annotation_metadata(
                    object_=parse_options, annotation=LlamaParseTierOptions, direction="write"
                ),
                "webhook_configurations": convert_and_respect_annotation_metadata(
                    object_=webhook_configurations,
                    annotation=typing.Sequence[LlamaParseWebhookConfiguration],
                    direction="write",
                ),
                "input_options": convert_and_respect_annotation_metadata(
                    object_=input_options, annotation=LlamaParseInputOptions, direction="write"
                ),
                "crop_box": convert_and_respect_annotation_metadata(
                    object_=crop_box, annotation=LlamaParseCropBox, direction="write"
                ),
                "page_ranges": convert_and_respect_annotation_metadata(
                    object_=page_ranges, annotation=LlamaParsePageRanges, direction="write"
                ),
                "disable_cache": disable_cache,
                "output_options": convert_and_respect_annotation_metadata(
                    object_=output_options, annotation=LlamaParseOutputOptions, direction="write"
                ),
                "processing_control": convert_and_respect_annotation_metadata(
                    object_=processing_control, annotation=LlamaParseProcessingControl, direction="write"
                ),
                "source_url": source_url,
                "http_proxy": http_proxy,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParsingJob,
                    parse_obj_as(
                        type_=ParsingJob,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_markdown_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MarkdownResult]:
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
        HttpResponse[MarkdownResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2alpha1/parse/job/{encode_path_param(job_id)}/result/markdown",
            method="GET",
            params={
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarkdownResult,
                    parse_obj_as(
                        type_=MarkdownResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_text_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TextResult]:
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
        HttpResponse[TextResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2alpha1/parse/job/{encode_path_param(job_id)}/result/text",
            method="GET",
            params={
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TextResult,
                    parse_obj_as(
                        type_=TextResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_structured_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[StructuredResult]:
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
        HttpResponse[StructuredResult]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2alpha1/parse/job/{encode_path_param(job_id)}/result/structured",
            method="GET",
            params={
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StructuredResult,
                    parse_obj_as(
                        type_=StructuredResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawAlphaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def upload_file_multipart(
        self,
        *,
        project_id: typing.Optional[str] = None,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ParsingJob]:
        """
        Parameters
        ----------
        project_id : typing.Optional[str]

        organization_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ParsingJob]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2alpha1/parse/upload",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParsingJob,
                    parse_obj_as(
                        type_=ParsingJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ParsingJob]:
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
        AsyncHttpResponse[ParsingJob]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2alpha1/parse/",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "client_name": client_name,
                "parse_options": convert_and_respect_annotation_metadata(
                    object_=parse_options, annotation=LlamaParseTierOptions, direction="write"
                ),
                "webhook_configurations": convert_and_respect_annotation_metadata(
                    object_=webhook_configurations,
                    annotation=typing.Sequence[LlamaParseWebhookConfiguration],
                    direction="write",
                ),
                "input_options": convert_and_respect_annotation_metadata(
                    object_=input_options, annotation=LlamaParseInputOptions, direction="write"
                ),
                "crop_box": convert_and_respect_annotation_metadata(
                    object_=crop_box, annotation=LlamaParseCropBox, direction="write"
                ),
                "page_ranges": convert_and_respect_annotation_metadata(
                    object_=page_ranges, annotation=LlamaParsePageRanges, direction="write"
                ),
                "disable_cache": disable_cache,
                "output_options": convert_and_respect_annotation_metadata(
                    object_=output_options, annotation=LlamaParseOutputOptions, direction="write"
                ),
                "processing_control": convert_and_respect_annotation_metadata(
                    object_=processing_control, annotation=LlamaParseProcessingControl, direction="write"
                ),
                "file_id": file_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParsingJob,
                    parse_obj_as(
                        type_=ParsingJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ParsingJob]:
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
        AsyncHttpResponse[ParsingJob]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2alpha1/parse/url",
            method="POST",
            params={
                "project_id": project_id,
                "organization_id": organization_id,
            },
            json={
                "client_name": client_name,
                "parse_options": convert_and_respect_annotation_metadata(
                    object_=parse_options, annotation=LlamaParseTierOptions, direction="write"
                ),
                "webhook_configurations": convert_and_respect_annotation_metadata(
                    object_=webhook_configurations,
                    annotation=typing.Sequence[LlamaParseWebhookConfiguration],
                    direction="write",
                ),
                "input_options": convert_and_respect_annotation_metadata(
                    object_=input_options, annotation=LlamaParseInputOptions, direction="write"
                ),
                "crop_box": convert_and_respect_annotation_metadata(
                    object_=crop_box, annotation=LlamaParseCropBox, direction="write"
                ),
                "page_ranges": convert_and_respect_annotation_metadata(
                    object_=page_ranges, annotation=LlamaParsePageRanges, direction="write"
                ),
                "disable_cache": disable_cache,
                "output_options": convert_and_respect_annotation_metadata(
                    object_=output_options, annotation=LlamaParseOutputOptions, direction="write"
                ),
                "processing_control": convert_and_respect_annotation_metadata(
                    object_=processing_control, annotation=LlamaParseProcessingControl, direction="write"
                ),
                "source_url": source_url,
                "http_proxy": http_proxy,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ParsingJob,
                    parse_obj_as(
                        type_=ParsingJob,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_markdown_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MarkdownResult]:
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
        AsyncHttpResponse[MarkdownResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2alpha1/parse/job/{encode_path_param(job_id)}/result/markdown",
            method="GET",
            params={
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MarkdownResult,
                    parse_obj_as(
                        type_=MarkdownResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_text_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TextResult]:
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
        AsyncHttpResponse[TextResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2alpha1/parse/job/{encode_path_param(job_id)}/result/text",
            method="GET",
            params={
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TextResult,
                    parse_obj_as(
                        type_=TextResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_structured_template(
        self,
        job_id: str,
        *,
        organization_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[StructuredResult]:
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
        AsyncHttpResponse[StructuredResult]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2alpha1/parse/job/{encode_path_param(job_id)}/result/structured",
            method="GET",
            params={
                "organization_id": organization_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StructuredResult,
                    parse_obj_as(
                        type_=StructuredResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
