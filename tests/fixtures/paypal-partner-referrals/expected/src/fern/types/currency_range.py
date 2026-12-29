

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class CurrencyRange(UniversalBaseModel):
    """
    The currency range, from the minimum inclusive amount to the maximum inclusive amount.
    """

    minimum_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The minimum inclusive amount for the range.
    """

    maximum_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The maximum inclusive amount for the range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
