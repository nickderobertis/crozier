

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .applied_agent_agent import AppliedAgentAgent


class AppliedAgent(UniversalBaseModel):
    agent: AppliedAgentAgent = pydantic.Field()
    """
    The copy in the Agents API.
    """

    id: str = pydantic.Field()
    """
    The managed agent's id, and the copy's name.
    """

    model: str = pydantic.Field()
    """
    The routed name of the Effort level a session of the copy starts at.
    """

    version: int = pydantic.Field()
    """
    The managed agent's version the copy carries: the live one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
