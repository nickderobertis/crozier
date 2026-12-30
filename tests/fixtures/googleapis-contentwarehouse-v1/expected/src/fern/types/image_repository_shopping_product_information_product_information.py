

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_shopping_product_information_bounding_box import (
    ImageRepositoryShoppingProductInformationBoundingBox,
)
from .image_repository_shopping_product_information_entity import ImageRepositoryShoppingProductInformationEntity
from .image_repository_shopping_product_information_product_information_token_group import (
    ImageRepositoryShoppingProductInformationProductInformationTokenGroup,
)


class ImageRepositoryShoppingProductInformationProductInformation(UniversalBaseModel):
    """
    Information about a single product. For ProductNet models, each product has one label with a detection score. The label is mapped to one or multiple category ids. For PRIMI generic feature models, each product can have multiple entities, and each entity has a score. The category_id and detection_score fields are not populated for PRIMI generic feature models.
    """

    category_id: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="categoryId"),
        pydantic.Field(
            alias="categoryId",
            description='The possible Merlot ids for the item. There may be more than one if the product detector result corresponds to a collection of merlot ids, which can\'t be easily grouped up to a common ancestor, for which the detector would still make sense for all the children. E.g. a detected "chair" can be either an indoor chair or an outdoor one, however in Merlot the common ancestor of the two is furniture.',
        ),
    ] = None
    """
    The possible Merlot ids for the item. There may be more than one if the product detector result corresponds to a collection of merlot ids, which can't be easily grouped up to a common ancestor, for which the detector would still make sense for all the children. E.g. a detected "chair" can be either an indoor chair or an outdoor one, however in Merlot the common ancestor of the two is furniture.
    """

    cluster_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="clusterIds"),
        pydantic.Field(
            alias="clusterIds",
            description="The k-d tree clusters for retrieval. Will be deprecated, use the token_groups instead. To add tokens/cluster_ids from new tokenization model in the future, add it to the token_groups.",
        ),
    ] = None
    """
    The k-d tree clusters for retrieval. Will be deprecated, use the token_groups instead. To add tokens/cluster_ids from new tokenization model in the future, add it to the token_groups.
    """

    detection_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="detectionScore"),
        pydantic.Field(alias="detectionScore", description="The localization detection score."),
    ] = None
    """
    The localization detection score.
    """

    embedding: typing.Optional[str] = pydantic.Field(default=None)
    """
    The serialized embedding values.
    """

    entities: typing.Optional[typing.List[ImageRepositoryShoppingProductInformationEntity]] = pydantic.Field(
        default=None
    )
    """
    The recognized entities and scores.
    """

    feature_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="featureType"),
        pydantic.Field(alias="featureType", description="Feature type (different detectors and embedders) requested."),
    ] = None
    """
    Feature type (different detectors and embedders) requested.
    """

    product_location: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryShoppingProductInformationBoundingBox],
        FieldMetadata(alias="productLocation"),
        pydantic.Field(alias="productLocation", description="The bounding box."),
    ] = None
    """
    The bounding box.
    """

    token_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryShoppingProductInformationProductInformationTokenGroup]],
        FieldMetadata(alias="tokenGroups"),
        pydantic.Field(alias="tokenGroups"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
