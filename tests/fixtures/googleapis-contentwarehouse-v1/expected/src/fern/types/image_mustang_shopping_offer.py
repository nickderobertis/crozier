

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_mustang_shopping_offer_inferred_image_types_item import ImageMustangShoppingOfferInferredImageTypesItem


class ImageMustangShoppingOffer(UniversalBaseModel):
    """
    A proto buffer to organize shopping offer info from Inventory & Policy Service.
    """

    inferred_image_types: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageMustangShoppingOfferInferredImageTypesItem]],
        FieldMetadata(alias="inferredImageTypes"),
        pydantic.Field(alias="inferredImageTypes"),
    ] = None
    ips_offer_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ipsOfferId"), pydantic.Field(alias="ipsOfferId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
