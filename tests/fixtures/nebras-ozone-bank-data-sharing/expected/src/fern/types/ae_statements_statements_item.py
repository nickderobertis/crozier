

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0
from .ae_statements_statements_item_closing_balance import AeStatementsStatementsItemClosingBalance
from .ae_statements_statements_item_expected_next_statement_item import (
    AeStatementsStatementsItemExpectedNextStatementItem,
)
from .ae_statements_statements_item_next_payment_item import AeStatementsStatementsItemNextPaymentItem
from .ae_statements_statements_item_opening_balance import AeStatementsStatementsItemOpeningBalance
from .ae_statements_statements_item_summary_item import AeStatementsStatementsItemSummaryItem


class AeStatementsStatementsItem(UniversalBaseModel):
    statement_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="StatementId"),
        pydantic.Field(alias="StatementId", description="Unique identifier/reference for the statement"),
    ]
    """
    Unique identifier/reference for the statement
    """

    statement_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="StatementDate"),
        pydantic.Field(alias="StatementDate", description="Date the statement was issued/generated"),
    ]
    """
    Date the statement was issued/generated
    """

    opening_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="OpeningDate"),
        pydantic.Field(alias="OpeningDate", description="Start date of the statement period"),
    ]
    """
    Start date of the statement period
    """

    closing_date: typing_extensions.Annotated[
        dt.date,
        FieldMetadata(alias="ClosingDate"),
        pydantic.Field(alias="ClosingDate", description="End date of the statement period"),
    ]
    """
    End date of the statement period
    """

    credit_line: typing_extensions.Annotated[
        typing.Optional[AeActiveOrHistoricCurrencyAndAmount0],
        FieldMetadata(alias="CreditLine"),
        pydantic.Field(alias="CreditLine"),
    ] = None
    opening_balance: typing_extensions.Annotated[
        AeStatementsStatementsItemOpeningBalance,
        FieldMetadata(alias="OpeningBalance"),
        pydantic.Field(alias="OpeningBalance"),
    ]
    closing_balance: typing_extensions.Annotated[
        AeStatementsStatementsItemClosingBalance,
        FieldMetadata(alias="ClosingBalance"),
        pydantic.Field(alias="ClosingBalance"),
    ]
    summary: typing_extensions.Annotated[
        typing.List[AeStatementsStatementsItemSummaryItem],
        FieldMetadata(alias="Summary"),
        pydantic.Field(
            alias="Summary",
            description="Array providing an aggregated summary of financial activities within the statement period, such as Purchase, Repayments, Fee, and Interest/Profit. Each object contains the total aggregated amount, currency, and the count of transactions for the corresponding SubTransactionType.",
        ),
    ]
    """
    Array providing an aggregated summary of financial activities within the statement period, such as Purchase, Repayments, Fee, and Interest/Profit. Each object contains the total aggregated amount, currency, and the count of transactions for the corresponding SubTransactionType.
    """

    expected_next_statement: typing_extensions.Annotated[
        typing.Optional[typing.List[AeStatementsStatementsItemExpectedNextStatementItem]],
        FieldMetadata(alias="ExpectedNextStatement"),
        pydantic.Field(
            alias="ExpectedNextStatement",
            description="Object containing projected finance charges or fees expected in the next statement cycle.",
        ),
    ] = None
    """
    Object containing projected finance charges or fees expected in the next statement cycle.
    """

    next_payment: typing_extensions.Annotated[
        typing.Optional[typing.List[AeStatementsStatementsItemNextPaymentItem]],
        FieldMetadata(alias="NextPayment"),
        pydantic.Field(alias="NextPayment", description="Object containing details related to the next payment due"),
    ] = None
    """
    Object containing details related to the next payment due
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
