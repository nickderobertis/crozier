

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .membership_tier import MembershipTier


class Participant(UniversalBaseModel):
    """
    Customer details.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Customer ID in the company.
    """

    inviter_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="inviterId"),
        pydantic.Field(alias="inviterId", description="ID of the inviting user in the company."),
    ] = None
    """
    ID of the inviting user in the company.
    """

    points: typing.Optional[float] = pydantic.Field(default=None)
    """
    Points available.
    """

    discount_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="discountRate"),
        pydantic.Field(alias="discountRate", description="Discount rate (as a percentage)."),
    ] = None
    """
    Discount rate (as a percentage).
    """

    cashback_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cashbackRate"),
        pydantic.Field(alias="cashbackRate", description="Cashback rate (as a percentage) for this UDS user."),
    ] = None
    """
    Cashback rate (as a percentage) for this UDS user.
    """

    cash_spent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cashSpent"),
        pydantic.Field(alias="cashSpent", description="Sum of paid with cash."),
    ] = None
    """
    Sum of paid with cash.
    """

    saved_funds: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="savedFunds"),
        pydantic.Field(alias="savedFunds", description="Sum of discount and sum of paid with points, certificates."),
    ] = None
    """
    Sum of discount and sum of paid with points, certificates.
    """

    invited_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="invitedCount"),
        pydantic.Field(alias="invitedCount", description="Number of recommendations."),
    ] = None
    """
    Number of recommendations.
    """

    effective_invited_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="effectiveInvitedCount"),
        pydantic.Field(alias="effectiveInvitedCount", description="Number of effective recommendations."),
    ] = None
    """
    Number of effective recommendations.
    """

    operations_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="operationsCount"),
        pydantic.Field(alias="operationsCount", description="Number of purchases."),
    ] = None
    """
    Number of purchases.
    """

    full_refunds_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fullRefundsCount"),
        pydantic.Field(alias="fullRefundsCount", description="Number of full refunds."),
    ] = None
    """
    Number of full refunds.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Note.
    """

    membership_tier: typing_extensions.Annotated[
        typing.Optional[MembershipTier], FieldMetadata(alias="membershipTier"), pydantic.Field(alias="membershipTier")
    ] = None
    date_created: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="dateCreated"),
        pydantic.Field(alias="dateCreated", description="Date when the customer joined the company."),
    ] = None
    """
    Date when the customer joined the company.
    """

    last_transaction_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastTransactionTime"),
        pydantic.Field(
            alias="lastTransactionTime", description="Date and time when the customer made the last transaction."
        ),
    ] = None
    """
    Date and time when the customer made the last transaction.
    """

    points_expire_in: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="pointsExpireIn"),
        pydantic.Field(alias="pointsExpireIn", description="Date and time when the customer's points will be expired."),
    ] = None
    """
    Date and time when the customer's points will be expired.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
