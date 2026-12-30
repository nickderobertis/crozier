

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_library_skill_capability_item import AgentLibrarySkillCapabilityItem
from .agent_plugin_capability_item import AgentPluginCapabilityItem


class AgentLibraryCapabilitiesResponse(UniversalBaseModel):
    agent_plugins: typing.List[AgentPluginCapabilityItem]
    skills: typing.List[AgentLibrarySkillCapabilityItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
