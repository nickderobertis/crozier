

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .person_payment_method import PersonPaymentMethod
from .person_role import PersonRole


class Person(UniversalBaseModel):
    """
    A person (applicant or co-applicant) on the financial assistance application.
    """

    role: typing.Optional[PersonRole] = pydantic.Field(default=None)
    """
    Role of the person
    """

    party_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="partyId"),
        pydantic.Field(alias="partyId", description="Party id (personId GUID) of the person"),
    ] = None
    """
    Party id (personId GUID) of the person
    """

    needs_interpreter: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="needsInterpreter"),
        pydantic.Field(alias="needsInterpreter", description="Whether the person needs an interpreter"),
    ] = None
    """
    Whether the person needs an interpreter
    """

    interpreter_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="interpreterLanguage"),
        pydantic.Field(alias="interpreterLanguage", description="Language the interpreter should use"),
    ] = None
    """
    Language the interpreter should use
    """

    had_work_last12months: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hadWorkLast12Months"),
        pydantic.Field(
            alias="hadWorkLast12Months", description="Whether the person had work during the last 12 months"
        ),
    ] = None
    """
    Whether the person had work during the last 12 months
    """

    had_work_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hadWorkDescription"),
        pydantic.Field(alias="hadWorkDescription", description="Description of the work the person had"),
    ] = None
    """
    Description of the work the person had
    """

    payment_method: typing_extensions.Annotated[
        typing.Optional[PersonPaymentMethod],
        FieldMetadata(alias="paymentMethod"),
        pydantic.Field(alias="paymentMethod", description="Payment method"),
    ] = None
    """
    Payment method
    """

    clearing_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clearingNumber"),
        pydantic.Field(alias="clearingNumber", description="Clearing number of the bank account"),
    ] = None
    """
    Clearing number of the bank account
    """

    account_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountNumber"),
        pydantic.Field(alias="accountNumber", description="Bank account number"),
    ] = None
    """
    Bank account number
    """

    other_payment_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="otherPaymentDescription"),
        pydantic.Field(alias="otherPaymentDescription", description="Description of the payment method when OTHER"),
    ] = None
    """
    Description of the payment method when OTHER
    """

    payment_same_as_previous: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="paymentSameAsPrevious"),
        pydantic.Field(
            alias="paymentSameAsPrevious", description="Whether the payment details are the same as previously used"
        ),
    ] = None
    """
    Whether the payment details are the same as previously used
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Email address used for notifications about the application
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Phone number used for SMS notifications about the application
    """

    notify_by_email: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="notifyByEmail"),
        pydantic.Field(
            alias="notifyByEmail", description="Whether the person wants notifications about the application by email"
        ),
    ] = None
    """
    Whether the person wants notifications about the application by email
    """

    notify_by_sms: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="notifyBySms"),
        pydantic.Field(
            alias="notifyBySms", description="Whether the person wants notifications about the application by SMS"
        ),
    ] = None
    """
    Whether the person wants notifications about the application by SMS
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
