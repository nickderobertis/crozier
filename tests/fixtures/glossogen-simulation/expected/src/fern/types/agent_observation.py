

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AgentObservation(UniversalBaseModel):
    """
    One agent's contribution to a Measurement.

    Used only when an agent-level breakdown is meaningful (e.g.
    content_filter_refusal per agent). Empty list otherwise.
    """

    agent_id: str
    value: float
    note: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
