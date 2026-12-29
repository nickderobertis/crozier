

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AgentTiming(UniversalBaseModel):
    """
    Display-only sum of measured native agent intervals in current projected trial results; not elapsed job time or lifetime retry usage.
    """

    duration_ms: typing.Optional[float] = None
    complete_trials: int
    partial_trials: int
    unavailable_trials: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
