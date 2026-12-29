

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cryptocurrency import Cryptocurrency
from .date_time import DateTime
from .money import Money
from .money_movement_affected_party import MoneyMovementAffectedParty
from .money_movement_reason import MoneyMovementReason
from .money_movement_type import MoneyMovementType


class MoneyMovement(UniversalBaseModel):
    """
    The Money movement details with party.
    """

    affected_party: typing.Optional[MoneyMovementAffectedParty] = pydantic.Field(default=None)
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

    type: typing.Optional[MoneyMovementType] = pydantic.Field(default=None)
    """
    The type of the money movement.
    """

    reason: typing.Optional[MoneyMovementReason] = pydantic.Field(default=None)
    """
    The reason for the money movement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
