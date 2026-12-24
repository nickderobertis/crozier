

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .i_search_debug_info import ISearchDebugInfo
from .toolbox_item_api_page_response import ToolboxItemApiPageResponse


class HomeAssetsResponse(ToolboxItemApiPageResponse):
    """
    Response from the HomeController's Assets endpoints
    """

    total_results: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalResults"),
        pydantic.Field(alias="totalResults", description="Gets or sets total results"),
    ] = None
    """
    Gets or sets total results
    """

    search_debug_info: typing_extensions.Annotated[
        typing.Optional[ISearchDebugInfo],
        FieldMetadata(alias="searchDebugInfo"),
        pydantic.Field(alias="searchDebugInfo", description="Gets or sets the search infra debug info"),
    ] = None
    """
    Gets or sets the search infra debug info
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
