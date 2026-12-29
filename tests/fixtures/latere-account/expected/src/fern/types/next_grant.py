

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NextGrant(UniversalBaseModel):
    """
    A person's next recurring grant, when one is set.
    """

    amount_micro: int = pydantic.Field()
    """
    The credit granted, in micro-USD.
    """

    at: dt.datetime = pydantic.Field()
    """
    When it lands. What is left of the current grant expires then.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
