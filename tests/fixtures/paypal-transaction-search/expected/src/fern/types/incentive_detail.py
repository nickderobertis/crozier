

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .money import Money


class IncentiveDetail(UniversalBaseModel):
    """
    The incentive details.
    """

    incentive_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of incentive, such as a special offer or coupon.
    """

    incentive_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The code that identifies an incentive, such as a coupon.
    """

    incentive_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The incentive amount.
    """

    incentive_program_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The incentive program code that identifies a merchant loyalty or incentive program.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
