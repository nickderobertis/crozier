

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .account_id import AccountId
from .balance_detail_list import BalanceDetailList
from .date_time import DateTime


class BalancesResponse(UniversalBaseModel):
    """
    The balances response information.
    """

    balances: typing.Optional[BalanceDetailList] = None
    account_id: typing.Optional[AccountId] = None
    as_of_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The requested date and time or the last date and time when the balances can be served, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    last_refresh_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the balances was last refreshed, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
