

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .agent_progress_type import AgentProgressType


class AgentProgress(UniversalBaseModel):
    agent_id: typing_extensions.Annotated[str, FieldMetadata(alias="agentId"), pydantic.Field(alias="agentId")]
    note: str
    type: typing.Optional[AgentProgressType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
