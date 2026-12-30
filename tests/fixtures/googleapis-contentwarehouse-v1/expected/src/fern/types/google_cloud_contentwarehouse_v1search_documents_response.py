

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1histogram_query_result import GoogleCloudContentwarehouseV1HistogramQueryResult
from .google_cloud_contentwarehouse_v1response_metadata import GoogleCloudContentwarehouseV1ResponseMetadata
from .google_cloud_contentwarehouse_v1search_documents_response_matching_document import (
    GoogleCloudContentwarehouseV1SearchDocumentsResponseMatchingDocument,
)


class GoogleCloudContentwarehouseV1SearchDocumentsResponse(UniversalBaseModel):
    """
    Response message for DocumentService.SearchDocuments.
    """

    histogram_query_results: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1HistogramQueryResult]],
        FieldMetadata(alias="histogramQueryResults"),
        pydantic.Field(
            alias="histogramQueryResults",
            description="The histogram results that match with the specified SearchDocumentsRequest.histogram_queries.",
        ),
    ] = None
    """
    The histogram results that match with the specified SearchDocumentsRequest.histogram_queries.
    """

    matching_documents: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1SearchDocumentsResponseMatchingDocument]],
        FieldMetadata(alias="matchingDocuments"),
        pydantic.Field(
            alias="matchingDocuments",
            description="The document entities that match the specified SearchDocumentsRequest.",
        ),
    ] = None
    """
    The document entities that match the specified SearchDocumentsRequest.
    """

    metadata: typing.Optional[GoogleCloudContentwarehouseV1ResponseMetadata] = pydantic.Field(default=None)
    """
    Additional information for the API invocation, such as the request tracking id.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="The token that specifies the starting position of the next page of results. This field is empty if there are no more results.",
        ),
    ] = None
    """
    The token that specifies the starting position of the next page of results. This field is empty if there are no more results.
    """

    question_answer: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="questionAnswer"),
        pydantic.Field(
            alias="questionAnswer", description="Experimental. Question answer from the query against the document."
        ),
    ] = None
    """
    Experimental. Question answer from the query against the document.
    """

    total_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalSize"),
        pydantic.Field(
            alias="totalSize",
            description='The total number of matched documents which is available only if the client set SearchDocumentsRequest.require_total_size to `true` or set SearchDocumentsRequest.total_result_size to `ESTIMATED_SIZE` or `ACTUAL_SIZE`. Otherwise, the value will be `-1`. Typically a UI would handle this condition by displaying "of many", for example: "Displaying 10 of many".',
        ),
    ] = None
    """
    The total number of matched documents which is available only if the client set SearchDocumentsRequest.require_total_size to `true` or set SearchDocumentsRequest.total_result_size to `ESTIMATED_SIZE` or `ACTUAL_SIZE`. Otherwise, the value will be `-1`. Typically a UI would handle this condition by displaying "of many", for example: "Displaying 10 of many".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudContentwarehouseV1SearchDocumentsResponse)
