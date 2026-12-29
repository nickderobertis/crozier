

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dispute_reason import DisputeReason
from .item_agreed_refund_details import ItemAgreedRefundDetails
from .item_booking_details import ItemBookingDetails
from .item_cancellation_details import ItemCancellationDetails
from .item_digital_download_details import ItemDigitalDownloadDetails
from .item_product_details import ItemProductDetails
from .item_service_details import ItemServiceDetails
from .item_type import ItemType
from .money import Money


class ItemInfo(UniversalBaseModel):
    """
    The information for a purchased item in a disputed transaction.
    """

    item_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item ID. If the merchant provides multiple pieces of evidence and the transaction has multiple item IDs, the merchant can use this value to associate a piece of evidence with an item ID.
    """

    item_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item name.
    """

    item_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item description.
    """

    item_quantity: typing.Optional[str] = pydantic.Field(default=None)
    """
    The count of the item in the dispute. Must be a whole number.
    """

    partner_transaction_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the transaction in the partner system. The partner transaction ID is returned at an item level because the partner might show different transactions for different items in the cart.
    """

    reason: typing.Optional[DisputeReason] = None
    dispute_amount: typing.Optional[Money] = pydantic.Field(default=None)
    """
    The amount of the item in the dispute.
    """

    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Any notes provided with the item.
    """

    item_type: typing.Optional[ItemType] = None
    product_details: typing.Optional[ItemProductDetails] = None
    service_details: typing.Optional[ItemServiceDetails] = None
    booking_details: typing.Optional[ItemBookingDetails] = None
    digital_download_details: typing.Optional[ItemDigitalDownloadDetails] = None
    cancellation_details: typing.Optional[ItemCancellationDetails] = None
    agreed_refund_details: typing.Optional[ItemAgreedRefundDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
