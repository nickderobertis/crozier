

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cryptocurrency import Cryptocurrency
from .date_time import DateTime
from .fund_movement_party import FundMovementParty
from .fund_movement_reason import FundMovementReason
from .fund_movement_type import FundMovementType
from .money import Money


class FundMovement(UniversalBaseModel):
    """
    This section contains the details about the fund movement of the parties ,time , direction and the reason for it.
    """

    party: typing.Optional[FundMovementParty] = pydantic.Field(default=None)
    """
    The affected party in the money movement.
    """

    amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount transferred as part of the money movement.
    """

    asset: typing.Optional[Cryptocurrency] = pydantic.Field(default=None)
    """
    The asset transferred as part of the money movement.
    """

    initiated_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the money movement was initiated, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    type: typing.Optional[FundMovementType] = pydantic.Field(default=None)
    """
    The type of the money movement.
    """

    reason: typing.Optional[FundMovementReason] = pydantic.Field(default=None)
    """
    The reason for the fund movement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
