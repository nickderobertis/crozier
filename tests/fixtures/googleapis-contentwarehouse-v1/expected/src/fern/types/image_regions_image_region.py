

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_regions_image_region_render_type import ImageRegionsImageRegionRenderType
from .image_understanding_indexing_feature import ImageUnderstandingIndexingFeature
from .image_understanding_indexing_label import ImageUnderstandingIndexingLabel
from .image_understanding_indexing_label_group import ImageUnderstandingIndexingLabelGroup
from .photos_vision_groundtruthdb_normalized_bounding_box import PhotosVisionGroundtruthdbNormalizedBoundingBox


class ImageRegionsImageRegion(UniversalBaseModel):
    """
    A single region within an image. NEXT_ID: 11
    """

    bounding_box: typing_extensions.Annotated[
        typing.Optional[PhotosVisionGroundtruthdbNormalizedBoundingBox],
        FieldMetadata(alias="boundingBox"),
        pydantic.Field(alias="boundingBox", description="The bounding box of the region."),
    ] = None
    """
    The bounding box of the region.
    """

    bounding_box_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="boundingBoxScore"),
        pydantic.Field(alias="boundingBoxScore", description="The confidence score associated with the bounding box."),
    ] = None
    """
    The confidence score associated with the bounding box.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier for the region within the image. The id is unique only among other regions in the image.
    """

    is_product: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isProduct"),
        pydantic.Field(
            alias="isProduct",
            description="Set true if the region represents a product, i.e., if any of its labels are on a product labels whitelist. See ImageRegionsConfig for details on the product whitelist.",
        ),
    ] = None
    """
    Set true if the region represents a product, i.e., if any of its labels are on a product labels whitelist. See ImageRegionsConfig for details on the product whitelist.
    """

    knn_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="knnScore"),
        pydantic.Field(
            alias="knnScore", description="The score for this region based on how visually similar its neighbors are."
        ),
    ] = None
    """
    The score for this region based on how visually similar its neighbors are.
    """

    label_group: typing_extensions.Annotated[
        typing.Optional[ImageUnderstandingIndexingLabelGroup],
        FieldMetadata(alias="labelGroup"),
        pydantic.Field(
            alias="labelGroup",
            description="The label group corresponding to the first LabelParams listed in ImageRegionsConfig.",
        ),
    ] = None
    """
    The label group corresponding to the first LabelParams listed in ImageRegionsConfig.
    """

    label_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="labelVersion"),
        pydantic.Field(
            alias="labelVersion", description="The version string of the labels with which the region was processed."
        ),
    ] = None
    """
    The version string of the labels with which the region was processed.
    """

    primary_label: typing_extensions.Annotated[
        typing.Optional[ImageUnderstandingIndexingLabel],
        FieldMetadata(alias="primaryLabel"),
        pydantic.Field(
            alias="primaryLabel",
            description="The primary label associated with the region. Specifically, the highest-scored whitelisted label associated with the region. See ImageRegionsConfig for details on the whitelist.",
        ),
    ] = None
    """
    The primary label associated with the region. Specifically, the highest-scored whitelisted label associated with the region. See ImageRegionsConfig for details on the whitelist.
    """

    render_type: typing_extensions.Annotated[
        typing.Optional[ImageRegionsImageRegionRenderType],
        FieldMetadata(alias="renderType"),
        pydantic.Field(alias="renderType"),
    ] = None
    starburst_v4: typing_extensions.Annotated[
        typing.Optional[ImageUnderstandingIndexingFeature],
        FieldMetadata(alias="starburstV4"),
        pydantic.Field(alias="starburstV4", description="The starburst v4 features and tokens for the region."),
    ] = None
    """
    The starburst v4 features and tokens for the region.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
