

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CreditAccountResponse(UniversalBaseModel):
    """
    Schema for credit account responses.
    """

    auto_refill_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable automatic refill
    """

    refill_threshold: typing.Optional[int] = pydantic.Field(default=None)
    """
    Balance threshold to trigger refill
    """

    refill_amount: typing.Optional[int] = pydantic.Field(default=None)
    """
    Amount to add when refilling
    """

    monthly_limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    Maximum credits per month
    """

    current_balance: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current credit balance
    """

    monthly_usage: typing.Optional[int] = pydantic.Field(default=None)
    """
    Credits used this month
    """

    average_daily_usage: typing.Optional[str] = pydantic.Field(default=None)
    """
    Average daily credit usage
    """

    id: str = pydantic.Field()
    """
    Account ID
    """

    user_id: str = pydantic.Field()
    """
    User ID
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    is_low_balance: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Check if balance is below refill threshold.
    """

    days_until_depleted: typing.Optional[float] = pydantic.Field(default=None)
    """
    Estimate days until balance depleted based on average usage.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
