

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchAnchorsThumbnailInfo(UniversalBaseModel):
    has_missing_starburst: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasMissingStarburst"),
        pydantic.Field(
            alias="hasMissingStarburst",
            description="Whether or not any of the anchor thumbnails have missing Starburst embeddings.",
        ),
    ] = None
    """
    Whether or not any of the anchor thumbnails have missing Starburst embeddings.
    """

    has_missing_thumbnails: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasMissingThumbnails"),
        pydantic.Field(
            alias="hasMissingThumbnails", description="Whether or not any of the anchors have missing thumbnails."
        ),
    ] = None
    """
    Whether or not any of the anchors have missing thumbnails.
    """

    thumbnail_diversity: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="thumbnailDiversity"),
        pydantic.Field(
            alias="thumbnailDiversity",
            description="A score representing how diverse a set of thumbnails is. This is currently defined as one minus the median pairwise cosine similarity between thumbnail Starburst embeddings.",
        ),
    ] = None
    """
    A score representing how diverse a set of thumbnails is. This is currently defined as one minus the median pairwise cosine similarity between thumbnail Starburst embeddings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
