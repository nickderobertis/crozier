

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StatsOut(UniversalBaseModel):
    """
    What this user has actually done with the product.

    Counted at request time from rows that already exist. Nothing here is
    maintained as a running total: a counter column would be a second source of
    truth for a number whose first source is one indexed `COUNT`, and it would be
    wrong the first time a delete missed it.

    **There is deliberately no token count.** Nothing in this application records
    model usage -- the supervisor asks for `stream_usage` but no handler collects
    it, and the ten bank specialists' spend is unobserved entirely. A "tokens"
    field would therefore have to read zero for every conversation ever held,
    which says something false rather than nothing.
    """

    chat_sessions: int
    messages_sent: int = pydantic.Field()
    """
    Turns the user wrote.
    """

    messages_received: int = pydantic.Field()
    """
    Answers the assistant wrote.
    """

    saved_tables: int
    automations: int
    reports: int
    unread_reports: int
    first_activity: typing.Optional[dt.datetime] = None
    last_activity: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
