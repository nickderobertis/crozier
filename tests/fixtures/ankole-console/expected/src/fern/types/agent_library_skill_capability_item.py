

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_library_skill_capability_item_source_kind import AgentLibrarySkillCapabilityItemSourceKind


class AgentLibrarySkillCapabilityItem(UniversalBaseModel):
    agent_plugin_id: typing.Optional[str] = None
    description: str
    effective_enabled: bool
    global_default_enabled: bool
    id: str
    name: str
    override_enabled: typing.Optional[bool] = None
    source_kind: AgentLibrarySkillCapabilityItemSourceKind

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
