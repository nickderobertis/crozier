

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .effort_level_id import EffortLevelId
from .effort_level_retention import EffortLevelRetention
from .effort_model import EffortModel
from .free_searches import FreeSearches
from .free_turns import FreeTurns
from .next_turn import NextTurn


class EffortLevel(UniversalBaseModel):
    available: bool = pydantic.Field()
    """
    Whether a message sent on the level now would be routed for the caller.
    """

    free_searches: typing.Optional[FreeSearches] = None
    free_turns: typing.Optional[FreeTurns] = None
    id: EffortLevelId = pydantic.Field()
    """
    The level's id.
    """

    models: typing.Optional[typing.List[EffortModel]] = pydantic.Field(default=None)
    """
    The models the level may run for the caller, in the level's order of preference: its pool as the caller's own narrowing leaves it, of what the caller's context is offered. Empty where the level runs nothing for the caller.
    """

    name: str = pydantic.Field()
    """
    The routed name a session's model is given for the level, `tier/<id>`. `tier/<id>/<model>` chooses one of the level's `models`.
    """

    next: typing.Optional[NextTurn] = None
    order: int = pydantic.Field()
    """
    The level's place, least effort first, from 0.
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Present when the level is not available: the refusal a message would get. `zero_retention` when Zero data retention is on for the caller in the token's context and no model of the level is served by an endpoint that keeps nothing; `model_tier_<id>_unavailable` when the level can run no model for the caller in the context now; `rate_limited` when only free models could run it and the free turns are used for now, by the caller today or by everyone this minute or today; and `budget_exhausted` when the wallet of the caller's context has spent past its credit, which closes every level until credit is added.
    """

    resets_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Present when `reason` is `rate_limited`: when the bound reached opens again, the moment a message's refusal names. The next minute for the bound on everyone's free turns a minute, else the next UTC day.
    """

    retention: typing.Optional[EffortLevelRetention] = pydantic.Field(default=None)
    """
    Whether a request on the level can be kept. `none` when no provider of any model the level may run for the caller's context keeps a request, or, while Zero data retention is on, when the level runs, its requests going only to such providers; `provider` when one may keep it under its own terms. Absent when that is not known for every such model, or the level may run none.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
