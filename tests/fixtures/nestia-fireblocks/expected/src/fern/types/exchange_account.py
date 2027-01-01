

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .exchange_asset import ExchangeAsset
from .exchange_trading_account import ExchangeTradingAccount
from .exchange_type import ExchangeType


class ExchangeAccount(UniversalBaseModel):
    id: typing.Optional[str] = None
    type: typing.Optional[ExchangeType] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name of the exchange account
    """

    status: typing.Optional[str] = None
    assets: typing.Optional[typing.List[ExchangeAsset]] = None
    trading_accounts: typing_extensions.Annotated[
        typing.Optional[typing.List[ExchangeTradingAccount]],
        FieldMetadata(alias="tradingAccounts"),
        pydantic.Field(alias="tradingAccounts"),
    ] = None
    is_subaccount: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSubaccount"),
        pydantic.Field(alias="isSubaccount", description="True if the account is a subaccount in an exchange"),
    ] = None
    """
    True if the account is a subaccount in an exchange
    """

    main_account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mainAccountId"),
        pydantic.Field(
            alias="mainAccountId", description="if the account is a sub-account, the ID of the main account"
        ),
    ] = None
    """
    if the account is a sub-account, the ID of the main account
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
