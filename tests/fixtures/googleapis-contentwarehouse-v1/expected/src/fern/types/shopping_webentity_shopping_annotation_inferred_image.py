

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .shopping_webentity_shopping_annotation_inferred_image_inferred_image_source import (
    ShoppingWebentityShoppingAnnotationInferredImageInferredImageSource,
)
from .shopping_webentity_shopping_annotation_inferred_image_inferred_image_type import (
    ShoppingWebentityShoppingAnnotationInferredImageInferredImageType,
)
from .shopping_webentity_shopping_annotation_inferred_image_neardup_info import (
    ShoppingWebentityShoppingAnnotationInferredImageNeardupInfo,
)


class ShoppingWebentityShoppingAnnotationInferredImage(UniversalBaseModel):
    """
    Images inferred from context instead of propagated from Shopping backends. The same image might be inferred via different means; then it may appear multiple times in Offer.inferred_images list with different values of inferred_image_type field.
    """

    inferred_image_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="inferredImageId"), pydantic.Field(alias="inferredImageId")
    ] = None
    inferred_image_source: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationInferredImageInferredImageSource],
        FieldMetadata(alias="inferredImageSource"),
        pydantic.Field(alias="inferredImageSource"),
    ] = None
    inferred_image_type: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationInferredImageInferredImageType],
        FieldMetadata(alias="inferredImageType"),
        pydantic.Field(alias="inferredImageType"),
    ] = None
    neardup_info: typing_extensions.Annotated[
        typing.Optional[typing.List[ShoppingWebentityShoppingAnnotationInferredImageNeardupInfo]],
        FieldMetadata(alias="neardupInfo"),
        pydantic.Field(
            alias="neardupInfo",
            description="This field will only be populated if the inferred image is a neardup of an inferred image. It stores the type and source of the images it is a neardup of.",
        ),
    ] = None
    """
    This field will only be populated if the inferred image is a neardup of an inferred image. It stores the type and source of the images it is a neardup of.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
