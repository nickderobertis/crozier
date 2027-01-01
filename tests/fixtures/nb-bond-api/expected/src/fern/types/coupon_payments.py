

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .big_int_string import BigIntString


class CouponPayments(UniversalBaseModel):
    """
    Coupon payment progress
    """

    total: typing.Optional[BigIntString] = None
    made: typing.Optional[BigIntString] = None
    remaining: typing.Optional[BigIntString] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
