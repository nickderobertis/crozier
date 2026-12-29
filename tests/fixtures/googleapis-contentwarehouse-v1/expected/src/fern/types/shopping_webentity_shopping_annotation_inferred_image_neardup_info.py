

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .shopping_webentity_shopping_annotation_inferred_image_neardup_info_inferred_image_source import (
    ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageSource,
)
from .shopping_webentity_shopping_annotation_inferred_image_neardup_info_inferred_image_type import (
    ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType,
)


class ShoppingWebentityShoppingAnnotationInferredImageNeardupInfo(UniversalBaseModel):
    inferred_image_source: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageSource],
        FieldMetadata(alias="inferredImageSource"),
        pydantic.Field(alias="inferredImageSource"),
    ] = None
    inferred_image_type: typing_extensions.Annotated[
        typing.Optional[ShoppingWebentityShoppingAnnotationInferredImageNeardupInfoInferredImageType],
        FieldMetadata(alias="inferredImageType"),
        pydantic.Field(alias="inferredImageType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
