

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ForkAtRoundSource(UniversalBaseModel):
    """
    Provenance for a run created via the fork-at-round endpoint.

    Rounds 1..``after_round`` stay complete and the fork plays
    ``rounds_after`` new rounds from ``after_round + 1``. No agent is
    replaced: every agent keeps its full reconstructed history, and the
    fork differs from the source only via merged knob overrides (e.g.
    ``postmortem_enabled``, ``scheduled_events``, ``round_count``).
    """

    source_run_id: str
    after_round: int
    rounds_after: int
    target_event_id: str
    forked_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
