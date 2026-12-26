

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .i_search_debug_info import ISearchDebugInfo
from .image_search_status import ImageSearchStatus
from .query_facets import QueryFacets
from .spell_checker_result import SpellCheckerResult
from .toolbox_item_api_page_response import ToolboxItemApiPageResponse


class ToolboxItemsPageResponse(ToolboxItemApiPageResponse):
    """
    toolbox items pagination response.
    """

    total_results: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalResults"),
        pydantic.Field(alias="totalResults", description="Gets or sets total results"),
    ] = None
    """
    Gets or sets total results
    """

    filtered_keyword: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="filteredKeyword"),
        pydantic.Field(
            alias="filteredKeyword", description="Gets or sets the filtered version of the query's filtered keyword"
        ),
    ] = None
    """
    Gets or sets the filtered version of the query's filtered keyword
    """

    search_debug_info: typing_extensions.Annotated[
        typing.Optional[ISearchDebugInfo],
        FieldMetadata(alias="searchDebugInfo"),
        pydantic.Field(alias="searchDebugInfo", description="Gets or sets the search infra debug info"),
    ] = None
    """
    Gets or sets the search infra debug info
    """

    spell_checker_result: typing_extensions.Annotated[
        typing.Optional[SpellCheckerResult],
        FieldMetadata(alias="spellCheckerResult"),
        pydantic.Field(alias="spellCheckerResult", description="Gets or sets the result of the spell checker"),
    ] = None
    """
    Gets or sets the result of the spell checker
    """

    query_facets: typing_extensions.Annotated[
        typing.Optional[QueryFacets],
        FieldMetadata(alias="queryFacets"),
        pydantic.Field(alias="queryFacets", description="Gets or sets the applied and available facets of a query."),
    ] = None
    """
    Gets or sets the applied and available facets of a query.
    """

    image_search_status: typing_extensions.Annotated[
        typing.Optional[ImageSearchStatus],
        FieldMetadata(alias="imageSearchStatus"),
        pydantic.Field(
            alias="imageSearchStatus",
            description="Gets or sets the status of image search, conveying whether the search succeeded or hit any errors.",
        ),
    ] = None
    """
    Gets or sets the status of image search, conveying whether the search succeeded or hit any errors.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
