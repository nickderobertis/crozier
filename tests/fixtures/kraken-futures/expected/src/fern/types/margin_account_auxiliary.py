

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MarginAccountAuxiliary(UniversalBaseModel):
    """
    A structure containing auxiliary account information.
    """

    usd: typing.Optional[float] = pydantic.Field(default=None)
    """
    The portfolio value of the account, in currency.
    """

    pv: typing.Optional[float] = pydantic.Field(default=None)
    """
    The portfolio value of the account, in currency.
    """

    pnl: typing.Optional[float] = pydantic.Field(default=None)
    """
    The PnL of current open positions of the account, in currency.
    """

    af: typing.Optional[float] = pydantic.Field(default=None)
    """
    The available funds of the account, in currency.
    """

    funding: typing.Optional[float] = pydantic.Field(default=None)
    """
    Funding related to the account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
