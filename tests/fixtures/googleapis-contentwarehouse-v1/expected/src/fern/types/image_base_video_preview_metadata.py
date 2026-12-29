

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_base_video_preview_metadata_state import ImageBaseVideoPreviewMetadataState
from .image_base_video_preview_metadata_type import ImageBaseVideoPreviewMetadataType


class ImageBaseVideoPreviewMetadata(UniversalBaseModel):
    """
    This message is used internally in Amarna and is also used to store information in the VideoWebAttachment portion of the websearch index. Only the following fields will be used in the index: VideoPreviewType type int32 width int32 height byte byte_size If more fields are added, please update this list.
    """

    byte_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteSize"),
        pydantic.Field(alias="byteSize", description="Size of the stored preview."),
    ] = None
    """
    Size of the stored preview.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    64 bit docid of the original video.
    """

    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    TODO (yzliu): consider using duration_ms as field name since it is number of milliseconds. Duration of the preview in ms.
    """

    expiration_timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expirationTimestampMicros"),
        pydantic.Field(
            alias="expirationTimestampMicros",
            description="Expiration timestamp of preview in microseconds since epoch.",
        ),
    ] = None
    """
    Expiration timestamp of preview in microseconds since epoch.
    """

    fprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    LINT.ThenChange(//depot/google3/video/crawl/indexing/signal_combiner.cc:video_preview) Fingerprint of the preview.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Height of the stored preview.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description='Mime type of the preview ("video/mp4").'),
    ] = None
    """
    Mime type of the preview ("video/mp4").
    """

    state: typing.Optional[ImageBaseVideoPreviewMetadataState] = pydantic.Field(default=None)
    """
    Indicates the state in Venom for this preview type.
    """

    timestamp: typing.Optional[int] = pydantic.Field(default=None)
    """
    Timestamp of start of preview in ms.
    """

    type: typing.Optional[ImageBaseVideoPreviewMetadataType] = pydantic.Field(default=None)
    """
    LINT.IfChange
    """

    video_segment_end_us: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoSegmentEndUs"),
        pydantic.Field(
            alias="videoSegmentEndUs",
            description="The end timestamp of the video segment in microseconds that this preview is generated from. Used for segmented video previews.",
        ),
    ] = None
    """
    The end timestamp of the video segment in microseconds that this preview is generated from. Used for segmented video previews.
    """

    video_segment_start_us: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoSegmentStartUs"),
        pydantic.Field(
            alias="videoSegmentStartUs",
            description="The start timestamp of the video segment in microseconds that this preview is generated from. Used for segmented video previews.",
        ),
    ] = None
    """
    The start timestamp of the video segment in microseconds that this preview is generated from. Used for segmented video previews.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Width of the stored preview.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
