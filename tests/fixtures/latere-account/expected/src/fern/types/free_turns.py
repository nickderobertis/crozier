

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FreeTurns(UniversalBaseModel):
    """
    Present where a daily bound on free turns applies to the caller on the level.
    """

    bound: int = pydantic.Field()
    """
    The turns one person may start on a free model of the level in a day.
    """

    resets_at: dt.datetime = pydantic.Field()
    """
    When the count resets.
    """

    used: int = pydantic.Field()
    """
    The turns the caller started on a free model of the level today.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
