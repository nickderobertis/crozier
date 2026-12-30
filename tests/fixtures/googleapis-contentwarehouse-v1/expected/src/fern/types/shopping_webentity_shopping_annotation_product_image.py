

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .shopping_webentity_shopping_annotation_product_image_product_image_type import (
    ShoppingWebentityShoppingAnnotationProductImageProductImageType,
)


class ShoppingWebentityShoppingAnnotationProductImage(UniversalBaseModel):
    """
    Images from the product-level representation (i.e. GPC). These images are currently only annotated 1) when no offers are available 2) on the product level
    """

    image_docid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageDocid"), pydantic.Field(alias="imageDocid")
    ] = None
    product_image_type: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationProductImageProductImageType],
        FieldMetadata(alias="productImageType"),
        pydantic.Field(alias="productImageType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
