

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CostsResultAmount(UniversalBaseModel):
    """
    The monetary value in its associated currency.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The numeric value of the cost.
    """

    currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    Lowercase ISO-4217 currency e.g. "usd"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
