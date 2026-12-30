

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HoldingAccounts(UniversalBaseModel):
    currency: typing.Optional[str] = pydantic.Field(default=None)
    """
    The currency of the account. All figures shown in this currency.
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    The amount of currency in the holding account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
