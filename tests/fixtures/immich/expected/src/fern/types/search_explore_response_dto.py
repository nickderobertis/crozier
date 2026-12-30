

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .search_explore_item import SearchExploreItem


class SearchExploreResponseDto(UniversalBaseModel):
    field_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="fieldName"), pydantic.Field(alias="fieldName", description="Explore field name")
    ]
    """
    Explore field name
    """

    items: typing.List[SearchExploreItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
