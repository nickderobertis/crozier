

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cash_type import CashType


class Cash(UniversalBaseModel):
    type: typing.Optional[CashType] = pydantic.Field(default=None)
    """
    The type of the account (always cashAccount).
    """

    balances: typing.Optional[typing.Dict[str, float]] = pydantic.Field(default=None)
    """
    A structure containing account balances.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
