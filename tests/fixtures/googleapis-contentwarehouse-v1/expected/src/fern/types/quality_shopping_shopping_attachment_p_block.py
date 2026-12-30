

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_shopping_shopping_attachment_p_block_image_info import QualityShoppingShoppingAttachmentPBlockImageInfo


class QualityShoppingShoppingAttachmentPBlock(UniversalBaseModel):
    """
    Next ID: 18
    """

    full_title: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fullTitle"),
        pydantic.Field(
            alias="fullTitle", description="Field full_title may contain duplicate info from title and list_title."
        ),
    ] = None
    """
    Field full_title may contain duplicate info from title and list_title.
    """

    image_docid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="imageDocid"),
        pydantic.Field(alias="imageDocid", description="Ordering for `image_docid`, and `image_info` are the same."),
    ] = None
    """
    Ordering for `image_docid`, and `image_info` are the same.
    """

    image_info: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityShoppingShoppingAttachmentPBlockImageInfo]],
        FieldMetadata(alias="imageInfo"),
        pydantic.Field(alias="imageInfo"),
    ] = None
    is_free_delivery: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isFreeDelivery"), pydantic.Field(alias="isFreeDelivery")
    ] = None
    is_free_return: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isFreeReturn"), pydantic.Field(alias="isFreeReturn")
    ] = None
    list_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="listTitle"), pydantic.Field(alias="listTitle")
    ] = None
    max_price_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxPriceValue"), pydantic.Field(alias="maxPriceValue")
    ] = None
    min_price_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minPriceValue"), pydantic.Field(alias="minPriceValue")
    ] = None
    price: typing.Optional[str] = None
    price_currency: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="priceCurrency"), pydantic.Field(alias="priceCurrency")
    ] = None
    price_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="priceValue"), pydantic.Field(alias="priceValue")
    ] = None
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Product info extracted by Product Blocks go/sdu-shopping-page-intro and go/product-block-extraction. Here is an example of a page with a ## list_title (Shoes) and 3 blocks with their own titles: | Shoes | | ---------------------| | * For Running | | ---------------------| | * Men's Hiking | | ---------------------| ## | * Dress Shoes | The field full_title is what we constructed to best describe the product in the block. For example, for the above 3 blocks, their full_titles will contain info from list_title: "Shoes For Running", "Shoes Men's Hiking", "Dress Shoes". Note that the list_title is not repeated for the 3rd block Real sample pages: http://screen/6UaoBtwWsLfbSKg http://screen/BDHRgDonKG3KcXu, http://screen/53tLwNaX8mmYzDz
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
