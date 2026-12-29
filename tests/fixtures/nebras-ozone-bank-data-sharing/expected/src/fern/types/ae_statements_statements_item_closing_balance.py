

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .ae_balance_with_categorization import AeBalanceWithCategorization
from .ae_credit_debit_indicator import AeCreditDebitIndicator


class AeStatementsStatementsItemClosingBalance(AeBalanceWithCategorization):
    credit_debit_indicator: typing_extensions.Annotated[
        AeCreditDebitIndicator,
        FieldMetadata(alias="CreditDebitIndicator"),
        pydantic.Field(alias="CreditDebitIndicator"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
