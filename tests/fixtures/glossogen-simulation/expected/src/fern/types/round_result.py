

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RoundResult(UniversalBaseModel):
    """
    Structured per-round outcome emitted by the scenario.

    Mirrors the ``RoundResultRecorded`` event. Single-team scenarios emit
    one entry per round with ``team_id=None``; multi-team scenarios emit one
    entry per team.
    """

    round_number: int
    success: bool
    team_id: typing.Optional[str] = None
    reason: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
