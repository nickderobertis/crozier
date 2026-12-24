

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .toolbox_item_debug_info import ToolboxItemDebugInfo


class ToolboxItem(UniversalBaseModel):
    """
    The model of an toolbox item
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    item id
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    item name
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[ToolboxItemDebugInfo],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="debug"),
    ] = None
    """
    debug
    """

    search_result_source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchResultSource"),
        pydantic.Field(alias="searchResultSource", description="Search result source eg SemanticScann, lexical"),
    ] = None
    """
    Search result source eg SemanticScann, lexical
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
