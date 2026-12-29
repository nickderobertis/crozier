

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_credit_debit_indicator import AeCreditDebitIndicator
from .cbuae_balance_type import CbuaeBalanceType
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8


class CbuaeTransactionBalance(UniversalBaseModel):
    """
    The balance of the account at the time of the transaction. The balance amount is qualified by the balance type value.
    """

    credit_debit_indicator: typing_extensions.Annotated[
        AeCreditDebitIndicator,
        FieldMetadata(alias="creditDebitIndicator"),
        pydantic.Field(alias="creditDebitIndicator"),
    ]
    balance_type: typing_extensions.Annotated[
        CbuaeBalanceType, FieldMetadata(alias="balanceType"), pydantic.Field(alias="balanceType")
    ]
    amount: ObActiveOrHistoricCurrencyAndAmount8

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
