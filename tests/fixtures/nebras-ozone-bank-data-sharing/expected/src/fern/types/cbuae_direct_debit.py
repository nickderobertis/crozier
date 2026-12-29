

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_direct_debit_frequency import CbuaeDirectDebitFrequency
from .direct_debit_status_enum import DirectDebitStatusEnum
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8


class CbuaeDirectDebit(UniversalBaseModel):
    """
    Account to or from which a cash entry is made.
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

    direct_debit_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="directDebitId"),
        pydantic.Field(
            alias="directDebitId",
            description="A unique and immutable identifier used to identify the direct debit resource. This identifier has no meaning to the account owner.",
        ),
    ]
    """
    A unique and immutable identifier used to identify the direct debit resource. This identifier has no meaning to the account owner.
    """

    mandate_identification: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="mandateIdentification"),
        pydantic.Field(
            alias="mandateIdentification",
            description="This is the unique and immutable reference to the User 1 for the Direct Debit mandate.",
        ),
    ]
    """
    This is the unique and immutable reference to the User 1 for the Direct Debit mandate.
    """

    direct_debit_status_code: typing_extensions.Annotated[
        DirectDebitStatusEnum,
        FieldMetadata(alias="directDebitStatusCode"),
        pydantic.Field(alias="directDebitStatusCode"),
    ]
    name: str = pydantic.Field()
    """
    This is the name of the regulated beneficiary entity that initiates the Direct Debit collection.
    """

    frequency: CbuaeDirectDebitFrequency = pydantic.Field()
    """
    Specifies the frequency of the Direct Debit collections to the User 1 account.
    """

    previous_payment_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="previousPaymentDateTime"),
        pydantic.Field(
            alias="previousPaymentDateTime",
            description="The date of most recent direct debit collection to the User account. All dates in the JSON payloads are represented in ISO 8601 date-time format.\nAll date-time fields in responses must include the timezone. An example is below:\n2017-04-05T10:43:07+00:00",
        ),
    ] = None
    """
    The date of most recent direct debit collection to the User account. All dates in the JSON payloads are represented in ISO 8601 date-time format.
    All date-time fields in responses must include the timezone. An example is below:
    2017-04-05T10:43:07+00:00
    """

    previous_payment_amount: typing_extensions.Annotated[
        typing.Optional[ObActiveOrHistoricCurrencyAndAmount8],
        FieldMetadata(alias="previousPaymentAmount"),
        pydantic.Field(alias="previousPaymentAmount"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
