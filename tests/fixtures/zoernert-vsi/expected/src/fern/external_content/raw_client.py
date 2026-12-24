

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from .types.get_external_config_response import GetExternalConfigResponse
from .types.post_external_analyze_request_analysis_type import PostExternalAnalyzeRequestAnalysisType
from .types.post_external_analyze_request_sources_item import PostExternalAnalyzeRequestSourcesItem
from .types.post_external_analyze_response import PostExternalAnalyzeResponse
from .types.post_external_browse_request_extraction_type import PostExternalBrowseRequestExtractionType
from .types.post_external_browse_response import PostExternalBrowseResponse
from .types.post_external_search_request_provider import PostExternalSearchRequestProvider
from .types.post_external_search_response import PostExternalSearchResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExternalContentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def perform_web_search(
        self,
        *,
        query: str,
        max_results: typing.Optional[int] = OMIT,
        provider: typing.Optional[PostExternalSearchRequestProvider] = OMIT,
        include_content: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostExternalSearchResponse]:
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
        HttpResponse[PostExternalSearchResponse]
            Search results
        """
        _response = self._client_wrapper.httpx_client.request(
            "external/search",
            method="POST",
            json={
                "query": query,
                "maxResults": max_results,
                "provider": provider,
                "includeContent": include_content,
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
                    PostExternalSearchResponse,
                    parse_obj_as(
                        type_=PostExternalSearchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def browse_and_extract_content_from_a_url(
        self,
        *,
        url: str,
        extraction_type: typing.Optional[PostExternalBrowseRequestExtractionType] = OMIT,
        include_metadata: typing.Optional[bool] = OMIT,
        wait_for_js: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostExternalBrowseResponse]:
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
        HttpResponse[PostExternalBrowseResponse]
            Extracted content
        """
        _response = self._client_wrapper.httpx_client.request(
            "external/browse",
            method="POST",
            json={
                "url": url,
                "extractionType": extraction_type,
                "includeMetadata": include_metadata,
                "waitForJs": wait_for_js,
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
                    PostExternalBrowseResponse,
                    parse_obj_as(
                        type_=PostExternalBrowseResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def analyze_external_content(
        self,
        *,
        sources: typing.Sequence[PostExternalAnalyzeRequestSourcesItem],
        analysis_type: typing.Optional[PostExternalAnalyzeRequestAnalysisType] = OMIT,
        max_sources: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostExternalAnalyzeResponse]:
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
        HttpResponse[PostExternalAnalyzeResponse]
            Analysis results
        """
        _response = self._client_wrapper.httpx_client.request(
            "external/analyze",
            method="POST",
            json={
                "sources": convert_and_respect_annotation_metadata(
                    object_=sources,
                    annotation=typing.Sequence[PostExternalAnalyzeRequestSourcesItem],
                    direction="write",
                ),
                "analysisType": analysis_type,
                "maxSources": max_sources,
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
                    PostExternalAnalyzeResponse,
                    parse_obj_as(
                        type_=PostExternalAnalyzeResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_external_content_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetExternalConfigResponse]:
        """
        Retrieve current external content service configuration and status

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetExternalConfigResponse]
            Configuration information
        """
        _response = self._client_wrapper.httpx_client.request(
            "external/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExternalConfigResponse,
                    parse_obj_as(
                        type_=GetExternalConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawExternalContentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def perform_web_search(
        self,
        *,
        query: str,
        max_results: typing.Optional[int] = OMIT,
        provider: typing.Optional[PostExternalSearchRequestProvider] = OMIT,
        include_content: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostExternalSearchResponse]:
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
        AsyncHttpResponse[PostExternalSearchResponse]
            Search results
        """
        _response = await self._client_wrapper.httpx_client.request(
            "external/search",
            method="POST",
            json={
                "query": query,
                "maxResults": max_results,
                "provider": provider,
                "includeContent": include_content,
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
                    PostExternalSearchResponse,
                    parse_obj_as(
                        type_=PostExternalSearchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def browse_and_extract_content_from_a_url(
        self,
        *,
        url: str,
        extraction_type: typing.Optional[PostExternalBrowseRequestExtractionType] = OMIT,
        include_metadata: typing.Optional[bool] = OMIT,
        wait_for_js: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostExternalBrowseResponse]:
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
        AsyncHttpResponse[PostExternalBrowseResponse]
            Extracted content
        """
        _response = await self._client_wrapper.httpx_client.request(
            "external/browse",
            method="POST",
            json={
                "url": url,
                "extractionType": extraction_type,
                "includeMetadata": include_metadata,
                "waitForJs": wait_for_js,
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
                    PostExternalBrowseResponse,
                    parse_obj_as(
                        type_=PostExternalBrowseResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def analyze_external_content(
        self,
        *,
        sources: typing.Sequence[PostExternalAnalyzeRequestSourcesItem],
        analysis_type: typing.Optional[PostExternalAnalyzeRequestAnalysisType] = OMIT,
        max_sources: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostExternalAnalyzeResponse]:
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
        AsyncHttpResponse[PostExternalAnalyzeResponse]
            Analysis results
        """
        _response = await self._client_wrapper.httpx_client.request(
            "external/analyze",
            method="POST",
            json={
                "sources": convert_and_respect_annotation_metadata(
                    object_=sources,
                    annotation=typing.Sequence[PostExternalAnalyzeRequestSourcesItem],
                    direction="write",
                ),
                "analysisType": analysis_type,
                "maxSources": max_sources,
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
                    PostExternalAnalyzeResponse,
                    parse_obj_as(
                        type_=PostExternalAnalyzeResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_external_content_configuration(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetExternalConfigResponse]:
        """
        Retrieve current external content service configuration and status

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetExternalConfigResponse]
            Configuration information
        """
        _response = await self._client_wrapper.httpx_client.request(
            "external/config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetExternalConfigResponse,
                    parse_obj_as(
                        type_=GetExternalConfigResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
