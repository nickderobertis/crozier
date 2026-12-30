

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_library_skill_capability_item import AgentLibrarySkillCapabilityItem


class AgentPluginCapabilityItem(UniversalBaseModel):
    description: str
    effective_enabled: bool
    global_default_enabled: bool
    id: str
    override_enabled: typing.Optional[bool] = None
    skills: typing.List[AgentLibrarySkillCapabilityItem]
    version: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
