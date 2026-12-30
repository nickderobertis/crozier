

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1document import GoogleCloudContentwarehouseV1Document
from .google_cloud_contentwarehouse_v1qa_result import GoogleCloudContentwarehouseV1QaResult


class GoogleCloudContentwarehouseV1SearchDocumentsResponseMatchingDocument(UniversalBaseModel):
    """
    Document entry with metadata inside SearchDocumentsResponse
    """

    document: typing.Optional[GoogleCloudContentwarehouseV1Document] = pydantic.Field(default=None)
    """
    Document that matches the specified SearchDocumentsRequest. This document only contains indexed metadata information.
    """

    matched_token_page_indices: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="matchedTokenPageIndices"),
        pydantic.Field(
            alias="matchedTokenPageIndices",
            description="Return the 1-based page indices where those pages have one or more matched tokens.",
        ),
    ] = None
    """
    Return the 1-based page indices where those pages have one or more matched tokens.
    """

    qa_result: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1QaResult],
        FieldMetadata(alias="qaResult"),
        pydantic.Field(
            alias="qaResult",
            description="Experimental. Additional result info if the question-answering feature is enabled.",
        ),
    ] = None
    """
    Experimental. Additional result info if the question-answering feature is enabled.
    """

    search_text_snippet: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchTextSnippet"),
        pydantic.Field(
            alias="searchTextSnippet",
            description="Contains snippets of text from the document full raw text that most closely match a search query's keywords, if available. All HTML tags in the original fields are stripped when returned in this field, and matching query keywords are enclosed in HTML bold tags. If the question-answering feature is enabled, this field will instead contain a snippet that answers the user's natural-language query. No HTML bold tags will be present, and highlights in the answer snippet can be found in QAResult.highlights.",
        ),
    ] = None
    """
    Contains snippets of text from the document full raw text that most closely match a search query's keywords, if available. All HTML tags in the original fields are stripped when returned in this field, and matching query keywords are enclosed in HTML bold tags. If the question-answering feature is enabled, this field will instead contain a snippet that answers the user's natural-language query. No HTML bold tags will be present, and highlights in the answer snippet can be found in QAResult.highlights.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GoogleCloudContentwarehouseV1SearchDocumentsResponseMatchingDocument)
