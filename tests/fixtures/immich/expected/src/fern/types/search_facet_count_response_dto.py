

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SearchFacetCountResponseDto(UniversalBaseModel):
    count: int = pydantic.Field()
    """
    Number of assets with this facet value
    """

    value: str = pydantic.Field()
    """
    Facet value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
