

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppliedAgentAgent(UniversalBaseModel):
    """
    The copy in the Agents API.
    """

    id: str = pydantic.Field()
    """
    The copy's agent id.
    """

    version: int = pydantic.Field()
    """
    The copy's version in the Agents API, which a new session runs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
