

from __future__ import annotations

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
from .goods_variant_type import GoodsVariantType
from .goods_varying_item_type_payment_subject import GoodsVaryingItemTypePaymentSubject
from .goods_varying_item_type_vat_code import GoodsVaryingItemTypeVatCode


class GoodsData_Category(UniversalBaseModel):
    """
    Goods properties.
    """

    type: typing.Literal["CATEGORY"] = "CATEGORY"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GoodsData_Item(UniversalBaseModel):
    """
    Goods properties.
    """

    type: typing.Literal["ITEM"] = "ITEM"
    sku: typing.Optional[str] = None
    price: typing.Optional[float] = None
    description: typing.Optional[str] = None
    offer: typing.Optional[GoodsItemTypeOffer] = None
    inventory: typing.Optional[GoodsInventory] = None
    photos: typing.Optional[GoodsPhotos] = None
    measurement: typing.Optional[GoodsMeasurement] = None
    increment: typing.Optional[float] = None
    min_quantity: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minQuantity"), pydantic.Field(alias="minQuantity")
    ] = None
    vat_code: typing_extensions.Annotated[
        typing.Optional[GoodsItemTypeVatCode], FieldMetadata(alias="vatCode"), pydantic.Field(alias="vatCode")
    ] = None
    payment_subject: typing_extensions.Annotated[
        typing.Optional[GoodsItemTypePaymentSubject],
        FieldMetadata(alias="paymentSubject"),
        pydantic.Field(alias="paymentSubject"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class GoodsData_VaryingItem(UniversalBaseModel):
    """
    Goods properties.
    """

    type: typing.Literal["VARYING_ITEM"] = "VARYING_ITEM"
    variants: typing.Optional[typing.List[GoodsVariantType]] = None
    description: typing.Optional[str] = None
    photos: typing.Optional[GoodsPhotos] = None
    vat_code: typing_extensions.Annotated[
        typing.Optional[GoodsVaryingItemTypeVatCode], FieldMetadata(alias="vatCode"), pydantic.Field(alias="vatCode")
    ] = None
    payment_subject: typing_extensions.Annotated[
        typing.Optional[GoodsVaryingItemTypePaymentSubject],
        FieldMetadata(alias="paymentSubject"),
        pydantic.Field(alias="paymentSubject"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


GoodsData = typing_extensions.Annotated[
    typing.Union[GoodsData_Category, GoodsData_Item, GoodsData_VaryingItem], pydantic.Field(discriminator="type")
]
