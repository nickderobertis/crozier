

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .error_info import ErrorInfo
from .facet_result import FacetResult
from .query_interpretation import QueryInterpretation
from .response_debug_info import ResponseDebugInfo
from .result_counts import ResultCounts
from .spell_result import SpellResult
from .structured_result import StructuredResult


class SearchResponse(UniversalBaseModel):
    """
    The search API response.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[ResponseDebugInfo],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Debugging information about the response."),
    ] = None
    """
    Debugging information about the response.
    """

    error_info: typing_extensions.Annotated[
        typing.Optional[ErrorInfo],
        FieldMetadata(alias="errorInfo"),
        pydantic.Field(alias="errorInfo", description="Error information about the response."),
    ] = None
    """
    Error information about the response.
    """

    facet_results: typing_extensions.Annotated[
        typing.Optional[typing.List[FacetResult]],
        FieldMetadata(alias="facetResults"),
        pydantic.Field(alias="facetResults", description="Repeated facet results."),
    ] = None
    """
    Repeated facet results.
    """

    has_more_results: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasMoreResults"),
        pydantic.Field(alias="hasMoreResults", description="Whether there are more search results matching the query."),
    ] = None
    """
    Whether there are more search results matching the query.
    """

    query_interpretation: typing_extensions.Annotated[
        typing.Optional[QueryInterpretation],
        FieldMetadata(alias="queryInterpretation"),
        pydantic.Field(
            alias="queryInterpretation",
            description="Query interpretation result for user query. Empty if query interpretation is disabled.",
        ),
    ] = None
    """
    Query interpretation result for user query. Empty if query interpretation is disabled.
    """

    result_count_estimate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resultCountEstimate"),
        pydantic.Field(alias="resultCountEstimate", description="The estimated result count for this query."),
    ] = None
    """
    The estimated result count for this query.
    """

    result_count_exact: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resultCountExact"),
        pydantic.Field(alias="resultCountExact", description="The exact result count for this query."),
    ] = None
    """
    The exact result count for this query.
    """

    result_counts: typing_extensions.Annotated[
        typing.Optional[ResultCounts],
        FieldMetadata(alias="resultCounts"),
        pydantic.Field(alias="resultCounts", description="Expanded result count information."),
    ] = None
    """
    Expanded result count information.
    """

    results: typing.Optional[typing.List["SearchResult"]] = pydantic.Field(default=None)
    """
    Results from a search query.
    """

    spell_results: typing_extensions.Annotated[
        typing.Optional[typing.List[SpellResult]],
        FieldMetadata(alias="spellResults"),
        pydantic.Field(alias="spellResults", description="Suggested spelling for the query."),
    ] = None
    """
    Suggested spelling for the query.
    """

    structured_results: typing_extensions.Annotated[
        typing.Optional[typing.List[StructuredResult]],
        FieldMetadata(alias="structuredResults"),
        pydantic.Field(
            alias="structuredResults",
            description="Structured results for the user query. These results are not counted against the page_size.",
        ),
    ] = None
    """
    Structured results for the user query. These results are not counted against the page_size.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .search_result import SearchResult

update_forward_refs(SearchResponse, SearchResult=SearchResult)
