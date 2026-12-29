

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_filters_response_filter_chains_item import GetFiltersResponseFilterChainsItem


class GetFiltersResponse(UniversalBaseModel):
    filter_chains: typing.Optional[typing.List[GetFiltersResponseFilterChainsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
