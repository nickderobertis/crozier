

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .album_response_dto import AlbumResponseDto
from .search_facet_response_dto import SearchFacetResponseDto


class SearchAlbumResponseDto(UniversalBaseModel):
    count: int = pydantic.Field()
    """
    Number of albums in this page
    """

    facets: typing.List[SearchFacetResponseDto]
    items: typing.List[AlbumResponseDto]
    total: int = pydantic.Field()
    """
    Total number of matching albums
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
