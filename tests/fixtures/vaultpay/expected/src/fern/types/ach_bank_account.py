

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ach_bank_account_account_holder_type import AchBankAccountAccountHolderType
from .ach_bank_account_account_type import AchBankAccountAccountType


class AchBankAccount(UniversalBaseModel):
    routing_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    9-digit ABA routing number
    """

    account_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Bank account number
    """

    account_type: typing.Optional[AchBankAccountAccountType] = None
    account_holder_name: typing.Optional[str] = None
    account_holder_type: typing.Optional[AchBankAccountAccountHolderType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
