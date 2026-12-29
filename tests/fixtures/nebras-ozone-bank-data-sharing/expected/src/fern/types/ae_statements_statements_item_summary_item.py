

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0
from .ae_credit_debit_indicator import AeCreditDebitIndicator
from .ae_statements_statements_item_summary_item_transaction_type import (
    AeStatementsStatementsItemSummaryItemTransactionType,
)
from .ae_sub_transaction_type import AeSubTransactionType


class AeStatementsStatementsItemSummaryItem(UniversalBaseModel):
    credit_debit_indicator: typing_extensions.Annotated[
        AeCreditDebitIndicator,
        FieldMetadata(alias="CreditDebitIndicator"),
        pydantic.Field(alias="CreditDebitIndicator"),
    ]
    transaction_type: typing_extensions.Annotated[
        typing.Optional[AeStatementsStatementsItemSummaryItemTransactionType],
        FieldMetadata(alias="TransactionType"),
        pydantic.Field(alias="TransactionType", description="Type of transaction activity."),
    ] = None
    """
    Type of transaction activity.
    """

    sub_transaction_type: typing_extensions.Annotated[
        AeSubTransactionType, FieldMetadata(alias="SubTransactionType"), pydantic.Field(alias="SubTransactionType")
    ]
    amount: typing_extensions.Annotated[
        AeActiveOrHistoricCurrencyAndAmount0, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]
    count: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="Count"),
        pydantic.Field(alias="Count", description="Number of transactions or occurrences for the transaction type"),
    ]
    """
    Number of transactions or occurrences for the transaction type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
