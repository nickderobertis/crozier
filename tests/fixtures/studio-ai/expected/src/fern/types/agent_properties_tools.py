

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_properties_tools_items import AgentPropertiesToolsItems


class AgentPropertiesTools(UniversalBaseModel):
    type: typing.Optional[str] = None
    items: typing.Optional[AgentPropertiesToolsItems] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
