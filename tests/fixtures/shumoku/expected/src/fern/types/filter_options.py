

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .filter_options_sites_item import FilterOptionsSitesItem
from .filter_options_tags_item import FilterOptionsTagsItem


class FilterOptions(UniversalBaseModel):
    sites: typing.List[FilterOptionsSitesItem]
    tags: typing.List[FilterOptionsTagsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
