

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunAgentSummary(UniversalBaseModel):
    """
    One agent's disclosed operational state in the team projection.
    """

    run_id: str
    agent_id: str
    display_name: typing.Optional[str] = None
    state: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
