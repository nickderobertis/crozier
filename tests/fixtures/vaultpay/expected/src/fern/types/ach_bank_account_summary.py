

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ach_bank_account_summary_account_type import AchBankAccountSummaryAccountType


class AchBankAccountSummary(UniversalBaseModel):
    bank_name: typing.Optional[str] = None
    last4: typing.Optional[str] = None
    account_type: typing.Optional[AchBankAccountSummaryAccountType] = None
    routing_number: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
