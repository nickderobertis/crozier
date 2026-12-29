

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .agent_properties_id import AgentPropertiesId
from .agent_properties_max_tokens import AgentPropertiesMaxTokens
from .agent_properties_model import AgentPropertiesModel
from .agent_properties_name import AgentPropertiesName
from .agent_properties_role import AgentPropertiesRole
from .agent_properties_system_prompt import AgentPropertiesSystemPrompt
from .agent_properties_temperature import AgentPropertiesTemperature
from .agent_properties_tools import AgentPropertiesTools


class AgentProperties(UniversalBaseModel):
    id: typing.Optional[AgentPropertiesId] = None
    name: typing.Optional[AgentPropertiesName] = None
    role: typing.Optional[AgentPropertiesRole] = None
    model: typing.Optional[AgentPropertiesModel] = None
    system_prompt: typing_extensions.Annotated[
        typing.Optional[AgentPropertiesSystemPrompt],
        FieldMetadata(alias="systemPrompt"),
        pydantic.Field(alias="systemPrompt"),
    ] = None
    tools: typing.Optional[AgentPropertiesTools] = None
    max_tokens: typing_extensions.Annotated[
        typing.Optional[AgentPropertiesMaxTokens], FieldMetadata(alias="maxTokens"), pydantic.Field(alias="maxTokens")
    ] = None
    temperature: typing.Optional[AgentPropertiesTemperature] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
