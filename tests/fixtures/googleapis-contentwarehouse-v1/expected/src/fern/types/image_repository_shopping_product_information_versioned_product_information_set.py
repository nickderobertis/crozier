

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_shopping_product_information_product_information import (
    ImageRepositoryShoppingProductInformationProductInformation,
)
from .image_repository_shopping_product_information_versioned_product_information_set_model_type import (
    ImageRepositoryShoppingProductInformationVersionedProductInformationSetModelType,
)


class ImageRepositoryShoppingProductInformationVersionedProductInformationSet(UniversalBaseModel):
    """
    Store ProductInformation for a given version of the models used in VSS.
    """

    model_type: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryShoppingProductInformationVersionedProductInformationSetModelType],
        FieldMetadata(alias="modelType"),
        pydantic.Field(alias="modelType", description="The type of the model."),
    ] = None
    """
    The type of the model.
    """

    products: typing.Optional[typing.List[ImageRepositoryShoppingProductInformationProductInformation]] = (
        pydantic.Field(default=None)
    )
    """
    List of ProductInformation for this version.
    """

    version: typing.Optional[int] = pydantic.Field(default=None)
    """
    The version of the models used in VSS. Newer version will have a higher version number.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
