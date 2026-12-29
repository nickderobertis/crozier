

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_index_frame_identifier import MediaIndexFrameIdentifier
from .media_index_region import MediaIndexRegion


class MediaIndexVideoFrame(UniversalBaseModel):
    """
    Data about a frame associated with the video.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The canonical docid of the frame.
    """

    frame_identifier: typing_extensions.Annotated[
        typing.Optional[MediaIndexFrameIdentifier],
        FieldMetadata(alias="frameIdentifier"),
        pydantic.Field(alias="frameIdentifier"),
    ] = None
    regions: typing.Optional[typing.List[MediaIndexRegion]] = pydantic.Field(default=None)
    """
    Metadata associated with regions within this frame.
    """

    starburst_features_v4: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="starburstFeaturesV4"),
        pydantic.Field(alias="starburstFeaturesV4", description="Starburst v4 embedding and tokens."),
    ] = None
    """
    Starburst v4 embedding and tokens.
    """

    starburst_tokens_v4: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="starburstTokensV4"),
        pydantic.Field(
            alias="starburstTokensV4",
            description="Note: due to the migration to Golden7-source Starburst v4 embedding, no starburst_tokens_v4 will be provided in video content corpus (go/video-content-corpus). But this field is kept in case other purposes may still use it in the proto.",
        ),
    ] = None
    """
    Note: due to the migration to Golden7-source Starburst v4 embedding, no starburst_tokens_v4 will be provided in video content corpus (go/video-content-corpus). But this field is kept in case other purposes may still use it in the proto.
    """

    thumbnail_type: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="thumbnailType"),
        pydantic.Field(
            alias="thumbnailType",
            description="Set of available thumbnail types for this frame. Should be valid image_base.ThumbnailType values (enumerated at http://google3/image/base/thumbnail-type.proto).",
        ),
    ] = None
    """
    Set of available thumbnail types for this frame. Should be valid image_base.ThumbnailType values (enumerated at http://google3/image/base/thumbnail-type.proto).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
