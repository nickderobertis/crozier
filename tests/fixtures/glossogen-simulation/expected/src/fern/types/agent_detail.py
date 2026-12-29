

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AgentDetail(UniversalBaseModel):
    """
    Full agent information for the run detail endpoint.
    """

    agent_id: str
    role_name: str
    channel_ids: typing.List[str]
    tool_names: typing.List[str]
    model: str
    provider: str
    system_prompt: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
