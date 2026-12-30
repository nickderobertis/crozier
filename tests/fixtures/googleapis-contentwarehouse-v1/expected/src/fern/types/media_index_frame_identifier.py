

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_index_frame_identifier_preview_frame_zero_variant import MediaIndexFrameIdentifierPreviewFrameZeroVariant


class MediaIndexFrameIdentifier(UniversalBaseModel):
    """
    Identifier for frames associated with a video.
    """

    preview_frame_zero_variant: typing_extensions.Annotated[
        typing.Optional[MediaIndexFrameIdentifierPreviewFrameZeroVariant],
        FieldMetadata(alias="previewFrameZeroVariant"),
        pydantic.Field(alias="previewFrameZeroVariant"),
    ] = None
    timestamp_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timestampMs"),
        pydantic.Field(
            alias="timestampMs", description="Offset of the frame from the beginning of the video (in milliseconds)."
        ),
    ] = None
    """
    Offset of the frame from the beginning of the video (in milliseconds).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
