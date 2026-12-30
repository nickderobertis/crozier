

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Candle(UniversalBaseModel):
    time: int = pydantic.Field()
    """
    Epoch time in milliseconds.
    """

    high: str = pydantic.Field()
    """
    The highest price during the period.
    """

    low: str = pydantic.Field()
    """
    The lowest price during the period.
    """

    open: str = pydantic.Field()
    """
    The opening price at the beginning of the period.
    """

    close: str = pydantic.Field()
    """
    The closing price at the end of the period.
    """

    volume: int = pydantic.Field()
    """
    The trading volume during the period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
