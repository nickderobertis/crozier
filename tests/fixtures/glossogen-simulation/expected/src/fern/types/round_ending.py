

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RoundEnding(UniversalBaseModel):
    """
    Reason a round's main phase ended.

    One entry per round end, across all scenarios. ``trigger`` matches the
    ``RoundEnded.trigger`` field (e.g. ``veyru_stabilized``,
    ``all_agents_idle``, ``veyru_collapsed``, ``round_timeout``).
    """

    round_number: int
    trigger: str
    timestamp: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
