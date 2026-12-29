

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_response_dto import AssetResponseDto
from .search_facet_response_dto import SearchFacetResponseDto


class SearchAssetResponseDto(UniversalBaseModel):
    count: int = pydantic.Field()
    """
    Number of assets in this page
    """

    facets: typing.List[SearchFacetResponseDto]
    items: typing.List[AssetResponseDto]
    next_cursor: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextCursor"),
        pydantic.Field(alias="nextCursor", description="Cursor for the next page of results"),
    ] = None
    """
    Cursor for the next page of results
    """

    next_page: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPage"),
        pydantic.Field(alias="nextPage", description="Next page token"),
    ] = None
    """
    Next page token
    """

    total: int = pydantic.Field()
    """
    Total number of matching assets
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
