

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_shopping_product_information_versioned_product_information_set import (
    ImageRepositoryShoppingProductInformationVersionedProductInformationSet,
)


class ImageRepositoryShoppingProductInformation(UniversalBaseModel):
    """
    A message containing embedding information and localization scores using the VSS product recognition module.
    """

    product_sets: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryShoppingProductInformationVersionedProductInformationSet]],
        FieldMetadata(alias="productSets"),
        pydantic.Field(
            alias="productSets",
            description="Information about versioned product sets found. There will be at most two versions present. The results from the current version of the models used in VSS and the results from the previous version of the models used. Note that not all products may have two version since the model might detect the product in one version and not the other.",
        ),
    ] = None
    """
    Information about versioned product sets found. There will be at most two versions present. The results from the current version of the models used in VSS and the results from the previous version of the models used. Note that not all products may have two version since the model might detect the product in one version and not the other.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
