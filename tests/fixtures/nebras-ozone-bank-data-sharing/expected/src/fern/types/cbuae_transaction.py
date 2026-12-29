

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_amount_with_categorization import AeAmountWithCategorization
from .ae_bank_transaction_code_structure import AeBankTransactionCodeStructure
from .ae_branch_and_financial_institution_identification61 import AeBranchAndFinancialInstitutionIdentification61
from .ae_cash_account60 import AeCashAccount60
from .ae_credit_debit_indicator import AeCreditDebitIndicator
from .ae_geo_location import AeGeoLocation
from .ae_payment_purpose_code import AePaymentPurposeCode
from .ae_sub_transaction_type import AeSubTransactionType
from .ae_transaction_card_instrument import AeTransactionCardInstrument
from .bill_details import BillDetails
from .cbuae_flags import CbuaeFlags
from .cbuae_transaction_balance import CbuaeTransactionBalance
from .cbuae_transaction_payment_modes import CbuaeTransactionPaymentModes
from .cbuae_transaction_status import CbuaeTransactionStatus
from .cbuae_transaction_transaction_mutability import CbuaeTransactionTransactionMutability
from .cbuae_transaction_transaction_type import CbuaeTransactionTransactionType
from .currency_exchange import CurrencyExchange
from .local_time_zone import LocalTimeZone
from .merchant_details import MerchantDetails
from .ob_active_or_historic_currency_and_amount6 import ObActiveOrHistoricCurrencyAndAmount6
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8
from .proprietary_bank_transaction_code import ProprietaryBankTransactionCode
from .terminal_id import TerminalId
from .transaction_date_time import TransactionDateTime


class CbuaeTransaction(UniversalBaseModel):
    """
    Provides further details on an entry in the report.
    """

    account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountId"),
        pydantic.Field(
            alias="accountId",
            description="A unique and immutable identifier produced by the financial institution to identify the account resource",
        ),
    ]
    """
    A unique and immutable identifier produced by the financial institution to identify the account resource
    """

    transaction_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="transactionId"),
        pydantic.Field(
            alias="transactionId", description="Unique identifier for the transaction within an servicing institution."
        ),
    ]
    """
    Unique identifier for the transaction within an servicing institution.
    """

    transaction_date_time: typing_extensions.Annotated[
        TransactionDateTime, FieldMetadata(alias="transactionDateTime"), pydantic.Field(alias="transactionDateTime")
    ]
    local_time_zone: typing_extensions.Annotated[
        typing.Optional[LocalTimeZone], FieldMetadata(alias="localTimeZone"), pydantic.Field(alias="localTimeZone")
    ] = None
    statement_reference: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="statementReference"),
        pydantic.Field(alias="statementReference", description="Unique reference for the statement."),
    ] = None
    """
    Unique reference for the statement.
    """

    transaction_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transactionReference"),
        pydantic.Field(alias="transactionReference", description="Unique reference for the transaction."),
    ] = None
    """
    Unique reference for the transaction.
    """

    transaction_type: typing_extensions.Annotated[
        CbuaeTransactionTransactionType,
        FieldMetadata(alias="transactionType"),
        pydantic.Field(alias="transactionType", description="The type of transaction"),
    ]
    """
    The type of transaction
    """

    sub_transaction_type: typing_extensions.Annotated[
        AeSubTransactionType, FieldMetadata(alias="subTransactionType"), pydantic.Field(alias="subTransactionType")
    ]
    terminal_id: typing_extensions.Annotated[
        typing.Optional[TerminalId], FieldMetadata(alias="terminalId"), pydantic.Field(alias="terminalId")
    ] = None
    flags: typing.Optional[typing.List[CbuaeFlags]] = pydantic.Field(default=None)
    """
    One-or-more flags applied to the transaction.
    """

    payment_modes: typing_extensions.Annotated[
        typing.Optional[CbuaeTransactionPaymentModes],
        FieldMetadata(alias="paymentModes"),
        pydantic.Field(alias="paymentModes", description="The mode of payment"),
    ] = None
    """
    The mode of payment
    """

    credit_debit_indicator: typing_extensions.Annotated[
        AeCreditDebitIndicator,
        FieldMetadata(alias="creditDebitIndicator"),
        pydantic.Field(alias="creditDebitIndicator"),
    ]
    status: CbuaeTransactionStatus = pydantic.Field()
    """
    Status of a transaction entry on the books of the account servicer.
    """

    transaction_mutability: typing_extensions.Annotated[
        typing.Optional[CbuaeTransactionTransactionMutability],
        FieldMetadata(alias="transactionMutability"),
        pydantic.Field(
            alias="transactionMutability", description="Specifies the Mutability of the Transaction record."
        ),
    ] = None
    """
    Specifies the Mutability of the Transaction record.
    """

    booking_date_time: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="bookingDateTime"),
        pydantic.Field(
            alias="bookingDateTime",
            description="Date and time when a transaction entry is posted to an account on the account servicer's books.",
        ),
    ]
    """
    Date and time when a transaction entry is posted to an account on the account servicer's books.
    """

    value_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="valueDateTime"),
        pydantic.Field(
            alias="valueDateTime",
            description="Date and time at which assets become available to the account owner in case of a credit entry, or cease to be available to the account owner in case of a debit transaction entry.",
        ),
    ] = None
    """
    Date and time at which assets become available to the account owner in case of a credit entry, or cease to be available to the account owner in case of a debit transaction entry.
    """

    transaction_information: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transactionInformation"),
        pydantic.Field(alias="transactionInformation", description="Further details of the transaction."),
    ] = None
    """
    Further details of the transaction.
    """

    amount: ObActiveOrHistoricCurrencyAndAmount8
    charge_amount: typing_extensions.Annotated[
        typing.Optional[ObActiveOrHistoricCurrencyAndAmount6],
        FieldMetadata(alias="chargeAmount"),
        pydantic.Field(alias="chargeAmount"),
    ] = None
    charge_amount_vat: typing_extensions.Annotated[
        typing.Optional[ObActiveOrHistoricCurrencyAndAmount8],
        FieldMetadata(alias="chargeAmountVat"),
        pydantic.Field(alias="chargeAmountVat"),
    ] = None
    currency_exchange: typing_extensions.Annotated[
        typing.Optional[CurrencyExchange],
        FieldMetadata(alias="currencyExchange"),
        pydantic.Field(alias="currencyExchange"),
    ] = None
    bank_transaction_code: typing_extensions.Annotated[
        typing.Optional[AeBankTransactionCodeStructure],
        FieldMetadata(alias="bankTransactionCode"),
        pydantic.Field(alias="bankTransactionCode"),
    ] = None
    proprietary_bank_transaction_code: typing_extensions.Annotated[
        typing.Optional[ProprietaryBankTransactionCode],
        FieldMetadata(alias="proprietaryBankTransactionCode"),
        pydantic.Field(alias="proprietaryBankTransactionCode"),
    ] = None
    balance: typing.Optional[CbuaeTransactionBalance] = pydantic.Field(default=None)
    """
    The balance of the account at the time of the transaction. The balance amount is qualified by the balance type value.
    """

    merchant_details: typing_extensions.Annotated[
        typing.Optional[MerchantDetails],
        FieldMetadata(alias="merchantDetails"),
        pydantic.Field(alias="merchantDetails"),
    ] = None
    creditor_agent: typing_extensions.Annotated[
        typing.Optional[AeBranchAndFinancialInstitutionIdentification61],
        FieldMetadata(alias="creditorAgent"),
        pydantic.Field(alias="creditorAgent"),
    ] = None
    creditor_account: typing_extensions.Annotated[
        typing.Optional[typing.List[AeCashAccount60]],
        FieldMetadata(alias="creditorAccount"),
        pydantic.Field(
            alias="creditorAccount",
            description="The creditor account for the transaction, when the transaction is a debit.",
        ),
    ] = None
    """
    The creditor account for the transaction, when the transaction is a debit.
    """

    debtor_agent: typing_extensions.Annotated[
        typing.Optional[AeBranchAndFinancialInstitutionIdentification61],
        FieldMetadata(alias="debtorAgent"),
        pydantic.Field(alias="debtorAgent"),
    ] = None
    debtor_account: typing_extensions.Annotated[
        typing.Optional[AeCashAccount60], FieldMetadata(alias="debtorAccount"), pydantic.Field(alias="debtorAccount")
    ] = None
    card_instrument: typing_extensions.Annotated[
        typing.Optional[AeTransactionCardInstrument],
        FieldMetadata(alias="cardInstrument"),
        pydantic.Field(alias="cardInstrument"),
    ] = None
    supplementary_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="supplementaryData"),
        pydantic.Field(
            alias="supplementaryData",
            description="Any additional data stored with the transaction that is displayed to the user or available in the statement.",
        ),
    ] = None
    """
    Any additional data stored with the transaction that is displayed to the user or available in the statement.
    """

    geo_location: typing_extensions.Annotated[
        typing.Optional[AeGeoLocation], FieldMetadata(alias="geoLocation"), pydantic.Field(alias="geoLocation")
    ] = None
    bill_details: typing_extensions.Annotated[
        typing.Optional[BillDetails], FieldMetadata(alias="billDetails"), pydantic.Field(alias="billDetails")
    ] = None
    payment_purpose_code: typing_extensions.Annotated[
        typing.Optional[AePaymentPurposeCode],
        FieldMetadata(alias="paymentPurposeCode"),
        pydantic.Field(alias="paymentPurposeCode"),
    ] = None
    is_primary_instrument: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPrimaryInstrument"),
        pydantic.Field(
            alias="isPrimaryInstrument", description="Indicates if the transaction is made with primary instrument."
        ),
    ] = None
    """
    Indicates if the transaction is made with primary instrument.
    """

    allocations: typing.Optional[AeAmountWithCategorization] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
