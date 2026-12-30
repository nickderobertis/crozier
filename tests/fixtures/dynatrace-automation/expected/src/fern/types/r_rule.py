

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .r_rule_byday_item import RRuleBydayItem
from .r_rule_byworkday import RRuleByworkday
from .r_rule_freq import RRuleFreq
from .r_rule_wkst import RRuleWkst


class RRule(UniversalBaseModel):
    freq: RRuleFreq
    datestart: dt.date = pydantic.Field()
    """
    The recurrence start.
    """

    interval: typing.Optional[int] = pydantic.Field(default=None)
    """
    The interval between each freq iteration.
    """

    wkst: typing.Optional[RRuleWkst] = pydantic.Field(default=None)
    """
    The week start day.
    """

    until: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Specifying the upper-bound limit of the recurrence.
    """

    bysetpos: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Each given integer will specify an occurrence number, corresponding to the nth occurrence of the rule inside the frequency period
    """

    bymonth: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The months to apply the recurrence to.
    """

    bymonthday: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The month days to apply the recurrence to.
    """

    byyearday: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The year days to apply the recurrence to.
    """

    byweekno: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    The week numbers to apply the recurrence to.
    """

    byday: typing.Optional[typing.List[RRuleBydayItem]] = pydantic.Field(default=None)
    """
    Define the weekdays where the recurrence will be applied.
    """

    byworkday: typing.Optional[RRuleByworkday] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
