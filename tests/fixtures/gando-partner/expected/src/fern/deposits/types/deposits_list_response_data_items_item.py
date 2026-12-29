

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .deposits_list_response_data_items_item_currency import DepositsListResponseDataItemsItemCurrency
from .deposits_list_response_data_items_item_status import DepositsListResponseDataItemsItemStatus


class DepositsListResponseDataItemsItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier of the caution
    """

    reference: str = pydantic.Field()
    """
    Unique reference code for the caution
    """

    amount: float = pydantic.Field()
    """
    Amount of the caution in euros
    """

    currency: DepositsListResponseDataItemsItemCurrency = pydantic.Field()
    """
    Currency code (always EUR)
    """

    status: DepositsListResponseDataItemsItemStatus = pydantic.Field()
    """
    Status of the caution: pending (waiting for next step), incomplete (client journey not finished), active (payment authorized), processing (being processed), captured (payment captured), close (caution closed by natural expiration / end of contract), cancelled (caution cancelled manually before activation or while active), payment_issue (payment issue at fee payment), capture_issue (capture/recovery issue)
    """

    rental_contract: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rentalContract"),
        pydantic.Field(alias="rentalContract", description="Rental contract reference"),
    ] = None
    """
    Rental contract reference
    """

    contract_start_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="contractStartAt"),
        pydantic.Field(alias="contractStartAt", description="Contract start date (ISO 8601)"),
    ] = None
    """
    Contract start date (ISO 8601)
    """

    contract_end_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="contractEndAt"),
        pydantic.Field(alias="contractEndAt", description="Contract end date (ISO 8601)"),
    ] = None
    """
    Contract end date (ISO 8601)
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientId"),
        pydantic.Field(
            alias="clientId", description="ID of the client associated with the caution (optional, can be null)"
        ),
    ] = None
    """
    ID of the client associated with the caution (optional, can be null)
    """

    is_archived: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isArchived"),
        pydantic.Field(alias="isArchived", description="Whether the caution is archived (soft-deleted)"),
    ] = None
    """
    Whether the caution is archived (soft-deleted)
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountId"),
        pydantic.Field(alias="accountId", description="ID of the account that owns the caution"),
    ] = None
    """
    ID of the account that owns the caution
    """

    stripe_payment_intent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stripePaymentIntentId"),
        pydantic.Field(
            alias="stripePaymentIntentId",
            description="Payment processor reference for the deposit authorisation (when present)",
        ),
    ] = None
    """
    Payment processor reference for the deposit authorisation (when present)
    """

    stripe_payment_method_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stripePaymentMethodId"),
        pydantic.Field(
            alias="stripePaymentMethodId",
            description="Payment processor reference for the saved card on the caution (when present)",
        ),
    ] = None
    """
    Payment processor reference for the saved card on the caution (when present)
    """

    start_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="startAt"),
        pydantic.Field(alias="startAt", description="Start date and time of the caution (ISO 8601 format)"),
    ] = None
    """
    Start date and time of the caution (ISO 8601 format)
    """

    expires_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(alias="expiresAt", description="Expiration date and time of the caution (ISO 8601 format)"),
    ] = None
    """
    Expiration date and time of the caution (ISO 8601 format)
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Creation date and time (ISO 8601 format)"),
    ]
    """
    Creation date and time (ISO 8601 format)
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="Last update date and time (ISO 8601 format)"),
    ]
    """
    Last update date and time (ISO 8601 format)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
