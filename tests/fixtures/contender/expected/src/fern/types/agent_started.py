

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .agent_started_type import AgentStartedType


class AgentStarted(UniversalBaseModel):
    agent_id: typing_extensions.Annotated[str, FieldMetadata(alias="agentId"), pydantic.Field(alias="agentId")]
    type: typing.Optional[AgentStartedType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
