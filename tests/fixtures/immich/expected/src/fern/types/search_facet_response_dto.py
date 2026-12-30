

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .search_facet_count_response_dto import SearchFacetCountResponseDto


class SearchFacetResponseDto(UniversalBaseModel):
    counts: typing.List[SearchFacetCountResponseDto]
    field_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="fieldName"), pydantic.Field(alias="fieldName", description="Facet field name")
    ]
    """
    Facet field name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
