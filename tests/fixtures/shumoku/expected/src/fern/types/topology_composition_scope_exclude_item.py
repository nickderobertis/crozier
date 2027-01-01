

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .topology_composition_scope_exclude_item_attr import TopologyCompositionScopeExcludeItemAttr


class TopologyCompositionScopeExcludeItem(UniversalBaseModel):
    attr: TopologyCompositionScopeExcludeItemAttr
    value: str
    key: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
