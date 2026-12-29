

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_vesper_video_thumbnail import DrishtiVesperVideoThumbnail
from .image_base_video_preview_metadata import ImageBaseVideoPreviewMetadata
from .image_repository_video_previews_debugging_info import ImageRepositoryVideoPreviewsDebuggingInfo


class ImageRepositoryVideoPreviewsVideoPreview(UniversalBaseModel):
    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The actual video preview bytes generated for the video.
    """

    debugging_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryVideoPreviewsDebuggingInfo],
        FieldMetadata(alias="debuggingInfo"),
        pydantic.Field(alias="debuggingInfo", description="Used for debugging only."),
    ] = None
    """
    Used for debugging only.
    """

    metadata: typing.Optional[ImageBaseVideoPreviewMetadata] = pydantic.Field(default=None)
    """
    The metadata associated with the preview (i.e. the type: 8k, 90k, etc.)
    """

    preview_frame_zero: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperVideoThumbnail],
        FieldMetadata(alias="previewFrameZero"),
        pydantic.Field(
            alias="previewFrameZero",
            description="0th frame image of the preview. This frame has the same resolution as the associated preview video bytes, as it is taken directly from the preview bytes in Venom/Viper processing. Right now, we only populate preview_frame_zero only for the VPREVIEW_TYPE_540K_ORIGINAL_HQ_LICENSED preview type. Note that preview_frame_zero.thumbnails(0).timestamp_ms() is the timestamp from the full video, not from the preview.",
        ),
    ] = None
    """
    0th frame image of the preview. This frame has the same resolution as the associated preview video bytes, as it is taken directly from the preview bytes in Venom/Viper processing. Right now, we only populate preview_frame_zero only for the VPREVIEW_TYPE_540K_ORIGINAL_HQ_LICENSED preview type. Note that preview_frame_zero.thumbnails(0).timestamp_ms() is the timestamp from the full video, not from the preview.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
