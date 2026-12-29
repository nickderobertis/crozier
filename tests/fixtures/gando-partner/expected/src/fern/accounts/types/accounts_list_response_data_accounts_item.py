

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accounts_list_response_data_accounts_item_status import AccountsListResponseDataAccountsItemStatus


class AccountsListResponseDataAccountsItem(UniversalBaseModel):
    account_id: str = pydantic.Field()
    """
    Gando rental operator account id. Use as `account_id` in Partner API calls.
    """

    external_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Your external id from partner connect, when provided at link time
    """

    company_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Legal or trade name of the rental operator
    """

    display_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Display name in Gando dashboards
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary contact email for the rental operator
    """

    linked_at: dt.datetime = pydantic.Field()
    """
    ISO 8601 timestamp when the partner link was created
    """

    status: AccountsListResponseDataAccountsItemStatus = pydantic.Field()
    """
    Partner link status: `active` (operations allowed) or `revoked` (403 on deposits)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
