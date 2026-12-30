

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .address import Address
from .contact_details import ContactDetails
from .order_status import OrderStatus
from .tracking_info import TrackingInfo


class OrderProperties(UniversalBaseModel):
    """
    Order properties.
    """

    contact_information: typing_extensions.Annotated[
        ContactDetails, FieldMetadata(alias="contactInformation"), pydantic.Field(alias="contactInformation")
    ]
    current_status: typing_extensions.Annotated[
        typing.Optional[OrderStatus], FieldMetadata(alias="currentStatus"), pydantic.Field(alias="currentStatus")
    ] = None
    delivery_tracking_info: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackingInfo]],
        FieldMetadata(alias="deliveryTrackingInfo"),
        pydantic.Field(
            alias="deliveryTrackingInfo",
            description="Tracking information for the package delivered to the customer whether it has an original or a replacement device.",
        ),
    ] = None
    """
    Tracking information for the package delivered to the customer whether it has an original or a replacement device.
    """

    order_history: typing_extensions.Annotated[
        typing.Optional[typing.List[OrderStatus]],
        FieldMetadata(alias="orderHistory"),
        pydantic.Field(alias="orderHistory", description="List of status changes in the order."),
    ] = None
    """
    List of status changes in the order.
    """

    return_tracking_info: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackingInfo]],
        FieldMetadata(alias="returnTrackingInfo"),
        pydantic.Field(
            alias="returnTrackingInfo",
            description="Tracking information for the package returned from the customer whether it has an original or a replacement device.",
        ),
    ] = None
    """
    Tracking information for the package returned from the customer whether it has an original or a replacement device.
    """

    serial_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serialNumber"),
        pydantic.Field(alias="serialNumber", description="Serial number of the device."),
    ] = None
    """
    Serial number of the device.
    """

    shipping_address: typing_extensions.Annotated[
        Address, FieldMetadata(alias="shippingAddress"), pydantic.Field(alias="shippingAddress")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
