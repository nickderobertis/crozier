

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .branch_info import BranchInfo
from .delivery_case import DeliveryCase


class DeliveryType_Pickup(UniversalBaseModel):
    """
    Method of receiving the order.
    """

    type: typing.Literal["PICKUP"] = "PICKUP"
    branch: typing.Optional[BranchInfo] = None
    receiver_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="receiverName"), pydantic.Field(alias="receiverName")
    ] = None
    receiver_phone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="receiverPhone"), pydantic.Field(alias="receiverPhone")
    ] = None
    user_comment: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userComment"), pydantic.Field(alias="userComment")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class DeliveryType_Delivery(UniversalBaseModel):
    """
    Method of receiving the order.
    """

    type: typing.Literal["DELIVERY"] = "DELIVERY"
    delivery_case: typing_extensions.Annotated[
        typing.Optional[DeliveryCase], FieldMetadata(alias="deliveryCase"), pydantic.Field(alias="deliveryCase")
    ] = None
    address: typing.Optional[str] = None
    receiver_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="receiverName"), pydantic.Field(alias="receiverName")
    ] = None
    receiver_phone: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="receiverPhone"), pydantic.Field(alias="receiverPhone")
    ] = None
    user_comment: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userComment"), pydantic.Field(alias="userComment")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


DeliveryType = typing_extensions.Annotated[
    typing.Union[DeliveryType_Pickup, DeliveryType_Delivery], pydantic.Field(discriminator="type")
]
