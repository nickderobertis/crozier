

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
from .cbuae_standing_order_standing_order_status_code import CbuaeStandingOrderStandingOrderStatusCode
from .cbuae_standing_order_standing_order_type import CbuaeStandingOrderStandingOrderType
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8
from .purpose_so import PurposeSo


class CbuaeStandingOrder(UniversalBaseModel):
    """
    Standing Orders for a specific AccountId
    """

    account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountId"),
        pydantic.Field(
            alias="accountId",
            description="The account identifer for the account from which the standing order is instructed.",
        ),
    ]
    """
    The account identifer for the account from which the standing order is instructed.
    """

    standing_order_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="standingOrderId"),
        pydantic.Field(alias="standingOrderId", description="Unique identifier for the standing order."),
    ]
    """
    Unique identifier for the standing order.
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
    standing_order_type: typing_extensions.Annotated[
        typing.Optional[CbuaeStandingOrderStandingOrderType],
        FieldMetadata(alias="standingOrderType"),
        pydantic.Field(alias="standingOrderType", description="The type of Standing Order."),
    ] = None
    """
    The type of Standing Order.
    """

    frequency: str = pydantic.Field()
    """
    The frequency that the Standing Order payments are executed from the account. Encoded with allowable values as follows:
    
    #### Individual Definitions:
    
    * NotKnown - SO frequency is not known (i.e. not provided)
    
    * EveryDay - SO frequency is Every day
    
    * EveryWorkingDay - SO frequency is every working day
    
    * IntervalDay - SO frequency is an interval specified in number of calendar days (2 to 31)
    
    * IntervalWeekDay - SO frequency is an interval specified in weeks (1 to 51), and the day within the week (1 to 7)
    
    * WeekInMonthDay - SO frequency is a monthly interval, specifying the week of the month (1 to 5) and day within the week (1 to 7)
    
    * IntervalMonthDay - SO frequency is an interval specified in months (between 1 to 6, 12, 24), specifying the day within the month (-5 to -1, 1 to 31)
    
    * QuarterDay - SO frequency is quarterly RECEIVED
    
    * BiAnnual - SO frequency is every 6 months
    
    * Annual - SO frequency is every year
    
    * RECEIVED = Paid on the 20th March, 19th June, 24th September and 20th December.
    
    #### Individual Patterns:
    
    * NotKnown (ScheduleCode)
    
    * EveryDay (ScheduleCode)
    
    * EveryWorkingDay (ScheduleCode)
    
    * IntervalDay:NoOfDay (ScheduleCode + NoOfDay)
    
    * IntervalWeekDay:IntervalInWeeks:DayInWeek (ScheduleCode + IntervalInWeeks + DayInWeek)
    
    * WeekInMonthDay:WeekInMonth:DayInWeek (ScheduleCode + WeekInMonth + DayInWeek)
    
    * IntervalMonthDay:IntervalInMonths:DayInMonth (ScheduleCode + IntervalInMonths + DayInMonth)
    
    * QuarterDay: + either (RECEIVED) ScheduleCode + QuarterDay
    
    The regular expression for this element combines five smaller versions for each permitted pattern. To aid legibility - the components are presented individually here:
    
    * NotKnown
    
    * EveryDay
    
    * EveryWorkingDay
    
    * IntervalDay:(([2-9])|([1-2][0-9])|3[0-1])
    
    * IntervalWeekDay:[1-51]:[1-7]
    
    * WeekInMonthDay:[1-5]:[1-7]
    
    * IntervalMonthDay:([1-6]|12|24):(-[1-5]|[1-9]|[12][0-9]|3[01])
    
    * QuarterDay:(RECEIVED)
    
    #### Full Regular Expression:
    
    * ^(NotKnown)$|^(EveryDay)$|^(EveryWorkingDay)$|^(IntervalDay:(([2-9])|([1-2][0-9])|3[0-1]))$|^(IntervalWeekDay:[1-51]:[1-7])$|^(WeekInMonthDay:[1-5]:[1-7])$|^(IntervalMonthDay:([1-6]|12|24):(-[1-5]|[1-9]|[12][0-9]|3[01]))$|^(QuarterDay:(RECEIVED))$"
    """

    creditor_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creditorReference"),
        pydantic.Field(
            alias="creditorReference",
            description="Unique reference in the context of the creditor, provided by the creditor to the User (Debtor), to unambiguously refer to the payment transaction. Usage: If available, the initiating party (i.e. Debtor) provides this reference in the structured remittance information, to enable reconciliation by the Creditor upon receipt of the amount of money. This field is populated by the User 1 (who is the initiating party of the payment e.g. the Debtor). Field is free format text.",
        ),
    ] = None
    """
    Unique reference in the context of the creditor, provided by the creditor to the User (Debtor), to unambiguously refer to the payment transaction. Usage: If available, the initiating party (i.e. Debtor) provides this reference in the structured remittance information, to enable reconciliation by the Creditor upon receipt of the amount of money. This field is populated by the User 1 (who is the initiating party of the payment e.g. the Debtor). Field is free format text.
    """

    purpose: typing.Optional[PurposeSo] = None
    first_payment_date_time: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="firstPaymentDateTime"),
        pydantic.Field(
            alias="firstPaymentDateTime",
            description="The date on which the first payment for a Standing Order schedule will be made.",
        ),
    ]
    """
    The date on which the first payment for a Standing Order schedule will be made.
    """

    next_payment_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="nextPaymentDateTime"),
        pydantic.Field(
            alias="nextPaymentDateTime",
            description="The date on which the next payment for a Standing Order schedule will be made.",
        ),
    ] = None
    """
    The date on which the next payment for a Standing Order schedule will be made.
    """

    last_payment_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastPaymentDateTime"),
        pydantic.Field(
            alias="lastPaymentDateTime",
            description="The date on which the last (most recent) payment for a Standing Order schedule was made.",
        ),
    ] = None
    """
    The date on which the last (most recent) payment for a Standing Order schedule was made.
    """

    final_payment_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="finalPaymentDateTime"),
        pydantic.Field(
            alias="finalPaymentDateTime",
            description="The date on which the final payment for a Standing Order schedule will be made.",
        ),
    ] = None
    """
    The date on which the final payment for a Standing Order schedule will be made.
    """

    number_of_payments: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numberOfPayments"),
        pydantic.Field(
            alias="numberOfPayments",
            description="Number of the payments that will be made in completing this frequency sequence including any executed since the sequence start date.",
        ),
    ] = None
    """
    Number of the payments that will be made in completing this frequency sequence including any executed since the sequence start date.
    """

    standing_order_status_code: typing_extensions.Annotated[
        CbuaeStandingOrderStandingOrderStatusCode,
        FieldMetadata(alias="standingOrderStatusCode"),
        pydantic.Field(
            alias="standingOrderStatusCode", description="Specifies the status of the standing order in code form."
        ),
    ]
    """
    Specifies the status of the standing order in code form.
    """

    first_payment_amount: typing_extensions.Annotated[
        ObActiveOrHistoricCurrencyAndAmount8,
        FieldMetadata(alias="firstPaymentAmount"),
        pydantic.Field(alias="firstPaymentAmount"),
    ]
    next_payment_amount: typing_extensions.Annotated[
        typing.Optional[ObActiveOrHistoricCurrencyAndAmount8],
        FieldMetadata(alias="nextPaymentAmount"),
        pydantic.Field(alias="nextPaymentAmount"),
    ] = None
    last_payment_amount: typing_extensions.Annotated[
        typing.Optional[ObActiveOrHistoricCurrencyAndAmount8],
        FieldMetadata(alias="lastPaymentAmount"),
        pydantic.Field(alias="lastPaymentAmount"),
    ] = None
    final_payment_amount: typing_extensions.Annotated[
        typing.Optional[ObActiveOrHistoricCurrencyAndAmount8],
        FieldMetadata(alias="finalPaymentAmount"),
        pydantic.Field(alias="finalPaymentAmount"),
    ] = None
    creditor_agent: typing_extensions.Annotated[
        typing.Optional[AeBranchAndFinancialInstitutionIdentification51],
        FieldMetadata(alias="creditorAgent"),
        pydantic.Field(alias="creditorAgent"),
    ] = None
    creditor_account: typing_extensions.Annotated[
        typing.Optional[typing.List[AeCashAccount50]],
        FieldMetadata(alias="creditorAccount"),
        pydantic.Field(
            alias="creditorAccount", description="List of Creditor Accounts for the standing order instruction."
        ),
    ] = None
    """
    List of Creditor Accounts for the standing order instruction.
    """

    supplementary_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="supplementaryData"),
        pydantic.Field(
            alias="supplementaryData",
            description="Any additional data stored with the standing order that is displayed to the user or available in the statement.",
        ),
    ] = None
    """
    Any additional data stored with the standing order that is displayed to the user or available in the statement.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
