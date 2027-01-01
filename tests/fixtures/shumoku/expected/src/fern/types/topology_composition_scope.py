

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .topology_composition_scope_exclude_item import TopologyCompositionScopeExcludeItem
from .topology_composition_scope_include_item import TopologyCompositionScopeIncludeItem


class TopologyCompositionScope(UniversalBaseModel):
    include: typing.Optional[typing.List[TopologyCompositionScopeIncludeItem]] = None
    exclude: typing.Optional[typing.List[TopologyCompositionScopeExcludeItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
