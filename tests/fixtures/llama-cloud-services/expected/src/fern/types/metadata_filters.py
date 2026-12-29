

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .filter_condition import FilterCondition


class MetadataFilters(UniversalBaseModel):
    """
    Metadata filters for vector stores.
    """

    filters: typing.List["MetadataFiltersFiltersItem"]
    condition: typing.Optional[FilterCondition] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .metadata_filters_filters_item import MetadataFiltersFiltersItem

update_forward_refs(MetadataFilters, MetadataFiltersFiltersItem=MetadataFiltersFiltersItem)
