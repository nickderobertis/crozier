

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_with_categorization import AeAmountWithCategorization
from .ae_balance_check_date_time import AeBalanceCheckDateTime
from .ae_credit_debit_indicator import AeCreditDebitIndicator
from .cbuae_balance_type import CbuaeBalanceType
from .cbuae_credit_line import CbuaeCreditLine
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8


class CbuaeBalance(UniversalBaseModel):
    """
    The properties of a given balance.
    """

    account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountId"),
        pydantic.Field(
            alias="accountId",
            description="A unique and immutable identifier produced by the financial institution to identify the account resource.This identifier has no meaning to the account owner (User 1).",
        ),
    ]
    """
    A unique and immutable identifier produced by the financial institution to identify the account resource.This identifier has no meaning to the account owner (User 1).
    """

    credit_debit_indicator: typing_extensions.Annotated[
        AeCreditDebitIndicator,
        FieldMetadata(alias="creditDebitIndicator"),
        pydantic.Field(alias="creditDebitIndicator"),
    ]
    balance_type: typing_extensions.Annotated[
        CbuaeBalanceType, FieldMetadata(alias="balanceType"), pydantic.Field(alias="balanceType")
    ]
    timestamp: AeBalanceCheckDateTime
    amount: ObActiveOrHistoricCurrencyAndAmount8
    credit_lines: typing_extensions.Annotated[
        typing.Optional[typing.List[CbuaeCreditLine]],
        FieldMetadata(alias="creditLines"),
        pydantic.Field(
            alias="creditLines",
            description="Set of elements used to provide details of credit lines available for the account.",
        ),
    ] = None
    """
    Set of elements used to provide details of credit lines available for the account.
    """

    components: typing.Optional[typing.List[AeAmountWithCategorization]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
