

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpotTeamRoundResult(UniversalBaseModel):
    """
    One team's outcome for one round (the correctness-gate + win/loss verdict).

    ``team_id`` is ``null`` in single-team mode. ``reason`` is the human-readable
    explanation written by ``judge_round_result`` (e.g. ``won, found 3/3, 465
    chars`` / ``did not submit (found 0/3, 576 chars)``).
    """

    round_number: int
    team_id: typing.Optional[str] = None
    success: bool
    reason: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
