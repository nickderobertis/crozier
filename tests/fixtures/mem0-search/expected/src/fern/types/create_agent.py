

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_agent_metadata import CreateAgentMetadata


class CreateAgent(UniversalBaseModel):
    agent_id: str
    name: typing.Optional[str] = None
    metadata: typing.Optional[CreateAgentMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
