

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accounts_list_response_data_accounts_item import AccountsListResponseDataAccountsItem


class AccountsListResponseData(UniversalBaseModel):
    accounts: typing.List[AccountsListResponseDataAccountsItem] = pydantic.Field()
    """
    Linked rental operator accounts for this partner
    """

    total: int = pydantic.Field()
    """
    Total number of accounts matching the filter
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
