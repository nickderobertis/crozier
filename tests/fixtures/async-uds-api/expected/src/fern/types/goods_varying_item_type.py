

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goods_photos import GoodsPhotos
from .goods_variant_type import GoodsVariantType
from .goods_varying_item_type_payment_subject import GoodsVaryingItemTypePaymentSubject
from .goods_varying_item_type_vat_code import GoodsVaryingItemTypeVatCode


class GoodsVaryingItemType(UniversalBaseModel):
    """
    Variant description.
    """

    variants: typing.Optional[typing.List[GoodsVariantType]] = pydantic.Field(default=None)
    """
    Variants of item.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Variant description.
    """

    photos: typing.Optional[GoodsPhotos] = None
    vat_code: typing_extensions.Annotated[
        typing.Optional[GoodsVaryingItemTypeVatCode],
        FieldMetadata(alias="vatCode"),
        pydantic.Field(alias="vatCode", description="VAT rate codes."),
    ] = None
    """
    VAT rate codes.
    """

    payment_subject: typing_extensions.Annotated[
        typing.Optional[GoodsVaryingItemTypePaymentSubject],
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
