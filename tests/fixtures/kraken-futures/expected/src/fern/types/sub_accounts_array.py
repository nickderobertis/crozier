

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .accounts import Accounts
from .futures_accounts import FuturesAccounts
from .holding_accounts import HoldingAccounts


class SubAccountsArray(UniversalBaseModel):
    account_uid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountUid"),
        pydantic.Field(alias="accountUid", description="The account UID"),
    ] = None
    """
    The account UID
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email associated with the account
    """

    full_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fullName"),
        pydantic.Field(alias="fullName", description="The full name associated with the account (nullable)"),
    ] = None
    """
    The full name associated with the account (nullable)
    """

    holding_accounts: typing_extensions.Annotated[
        typing.Optional[typing.List[HoldingAccounts]],
        FieldMetadata(alias="holdingAccounts"),
        pydantic.Field(alias="holdingAccounts"),
    ] = None
    futures_accounts: typing_extensions.Annotated[
        typing.Optional[typing.List[FuturesAccounts]],
        FieldMetadata(alias="futuresAccounts"),
        pydantic.Field(alias="futuresAccounts"),
    ] = None
    flex_account: typing_extensions.Annotated[
        typing.Optional[Accounts], FieldMetadata(alias="flexAccount"), pydantic.Field(alias="flexAccount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
