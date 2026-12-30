

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goods_inventory import GoodsInventory
from .goods_item_type_offer import GoodsItemTypeOffer
from .goods_item_type_payment_subject import GoodsItemTypePaymentSubject
from .goods_item_type_vat_code import GoodsItemTypeVatCode
from .goods_measurement import GoodsMeasurement
from .goods_photos import GoodsPhotos


class GoodsItemType(UniversalBaseModel):
    sku: typing.Optional[str] = pydantic.Field(default=None)
    """
    Item stock number.
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    Item price.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Item description.
    """

    offer: typing.Optional[GoodsItemTypeOffer] = pydantic.Field(default=None)
    """
    Promotional information.
    """

    inventory: typing.Optional[GoodsInventory] = None
    photos: typing.Optional[GoodsPhotos] = None
    measurement: typing.Optional[GoodsMeasurement] = None
    increment: typing.Optional[float] = pydantic.Field(default=None)
    """
    Amount of the item that the buyer can increase or decrease by 1 interval
    """

    min_quantity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minQuantity"),
        pydantic.Field(alias="minQuantity", description="Minimal quantity of item for order"),
    ] = None
    """
    Minimal quantity of item for order
    """

    vat_code: typing_extensions.Annotated[
        typing.Optional[GoodsItemTypeVatCode],
        FieldMetadata(alias="vatCode"),
        pydantic.Field(alias="vatCode", description="VAT rate codes."),
    ] = None
    """
    VAT rate codes.
    """

    payment_subject: typing_extensions.Annotated[
        typing.Optional[GoodsItemTypePaymentSubject],
        FieldMetadata(alias="paymentSubject"),
        pydantic.Field(alias="paymentSubject", description="Payment item attribute."),
    ] = None
    """
    Payment item attribute.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
