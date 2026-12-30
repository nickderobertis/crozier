

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency_code import CurrencyCode
from .money import Money


class BalanceDetail(UniversalBaseModel):
    """
    The Balance information.
    """

    currency: CurrencyCode = pydantic.Field()
    """
    Currency Code of the balances listed.
    """

    primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Optional field representing if the currency is primary currency or not.
    """

    total_balance: Money = pydantic.Field()
    """
    The total amount in PayPal account. It is the sum of all the other balances.
    """

    available_balance: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount of cash in an Account which is at the customer's disposal. This amount is captured at settlement cutoff time in the user's time zone as defined for the user.
    """

    withheld_balance: typing.Optional[Money] = pydantic.Field(default=None)
    """
    Balance withheld in the account. The portion of funds that PayPal holds for the customer that is not currently at the customer's disposal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
