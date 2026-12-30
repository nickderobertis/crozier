

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spend_day import SpendDay


class Spend(UniversalBaseModel):
    days: typing.List[SpendDay] = pydantic.Field()
    """
    One entry for each UTC day asked, oldest first, today last; a day with no spending reads zero in both.
    """

    pool_micro: int = pydantic.Field()
    """
    What proactive work may spend in a rolling 7 days: `share_bps` of `spendable_micro` plus `proactive_week_micro`, in micro-USD. A trigger's firing and a wake start nothing while `proactive_week_micro` is at it.
    """

    proactive_week_micro: int = pydantic.Field()
    """
    What proactive work spent in the last 7 days, in micro-USD.
    """

    share_bps: int = pydantic.Field()
    """
    The share of the person's credit that goes to proactive work, in basis points: 2000 until they have spent for 28 days, then between 500 and 5000.
    """

    share_moved_at: dt.datetime = pydantic.Field()
    """
    When the share last moved, or was first read. It moves again once 7 days have passed.
    """

    spendable_micro: int = pydantic.Field()
    """
    The credit the wallet can spend now, in micro-USD, as the wallet read's `spendable_micro`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
