

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_filters_response_filter_chains_item_filters_item import GetFiltersResponseFilterChainsItemFiltersItem


class GetFiltersResponseFilterChainsItem(UniversalBaseModel):
    name: typing.Optional[str] = None
    filters: typing.Optional[typing.List[GetFiltersResponseFilterChainsItemFiltersItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
