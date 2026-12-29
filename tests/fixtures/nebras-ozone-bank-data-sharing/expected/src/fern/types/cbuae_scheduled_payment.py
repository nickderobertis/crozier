

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .account_holder_name import AccountHolderName
from .account_holder_short_name import AccountHolderShortName
from .ae_branch_and_financial_institution_identification51 import AeBranchAndFinancialInstitutionIdentification51
from .ae_cash_account50 import AeCashAccount50
from .cbuae_scheduled_payment_scheduled_type import CbuaeScheduledPaymentScheduledType
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8


class CbuaeScheduledPayment(UniversalBaseModel):
    """
    Scheduled Payments for a specific AccountId
    """

    account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountId"),
        pydantic.Field(
            alias="accountId",
            description="The account identifer for the account from which the scheduled payment is made.",
        ),
    ]
    """
    The account identifer for the account from which the scheduled payment is made.
    """

    scheduled_payment_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="scheduledPaymentId"),
        pydantic.Field(alias="scheduledPaymentId", description="Unique identifier for the scheduled payment."),
    ]
    """
    Unique identifier for the scheduled payment.
    """

    account_holder_name: typing_extensions.Annotated[
        typing.Optional[AccountHolderName],
        FieldMetadata(alias="accountHolderName"),
        pydantic.Field(alias="accountHolderName"),
    ] = None
    account_holder_short_name: typing_extensions.Annotated[
        typing.Optional[AccountHolderShortName],
        FieldMetadata(alias="accountHolderShortName"),
        pydantic.Field(alias="accountHolderShortName"),
    ] = None
    scheduled_type: typing_extensions.Annotated[
        CbuaeScheduledPaymentScheduledType,
        FieldMetadata(alias="scheduledType"),
        pydantic.Field(
            alias="scheduledType",
            description='Specifies the type of scheduled payment date provided under ScheduledPaymentDateTime.\n  Encoded with allowable values of:\n  "Arrival" - User1 specifies the date for the arrival of funds in the beneficiary (Creditor) account\n  "Execution" - User1 specifies the date which the payment needs to be executed from the User 1 (Debtor) account.',
        ),
    ]
    """
    Specifies the type of scheduled payment date provided under ScheduledPaymentDateTime.
      Encoded with allowable values of:
      "Arrival" - User1 specifies the date for the arrival of funds in the beneficiary (Creditor) account
      "Execution" - User1 specifies the date which the payment needs to be executed from the User 1 (Debtor) account.
    """

    scheduled_payment_date_time: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="scheduledPaymentDateTime"),
        pydantic.Field(
            alias="scheduledPaymentDateTime",
            description="The date and time of the scheduled payment. All dates in the JSON payloads are represented in ISO 8601 date-time format.\nAll date-time fields in responses must include the timezone. An example is below:\n2017-04-05T10:43:07+00:00",
        ),
    ]
    """
    The date and time of the scheduled payment. All dates in the JSON payloads are represented in ISO 8601 date-time format.
    All date-time fields in responses must include the timezone. An example is below:
    2017-04-05T10:43:07+00:00
    """

    creditor_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creditorReference"),
        pydantic.Field(alias="creditorReference", description="The creditor reference for the scheduled payment."),
    ] = None
    """
    The creditor reference for the scheduled payment.
    """

    debtor_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="debtorReference"),
        pydantic.Field(alias="debtorReference", description="The debitor reference for the scheduled payment."),
    ] = None
    """
    The debitor reference for the scheduled payment.
    """

    instructed_amount: typing_extensions.Annotated[
        ObActiveOrHistoricCurrencyAndAmount8,
        FieldMetadata(alias="instructedAmount"),
        pydantic.Field(alias="instructedAmount"),
    ]
    creditor_agent: typing_extensions.Annotated[
        typing.Optional[AeBranchAndFinancialInstitutionIdentification51],
        FieldMetadata(alias="creditorAgent"),
        pydantic.Field(alias="creditorAgent"),
    ] = None
    creditor_account: typing_extensions.Annotated[
        typing.Optional[typing.List[AeCashAccount50]],
        FieldMetadata(alias="creditorAccount"),
        pydantic.Field(
            alias="creditorAccount", description="Provides the list of details to identify the beneficiary account."
        ),
    ] = None
    """
    Provides the list of details to identify the beneficiary account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
