

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .delivery_case import DeliveryCase
from .receiver_info import ReceiverInfo


class Delivery(ReceiverInfo):
    """
    Order delivery.
    """

    delivery_case: typing_extensions.Annotated[
        typing.Optional[DeliveryCase], FieldMetadata(alias="deliveryCase"), pydantic.Field(alias="deliveryCase")
    ] = None
    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    Delivery address.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
