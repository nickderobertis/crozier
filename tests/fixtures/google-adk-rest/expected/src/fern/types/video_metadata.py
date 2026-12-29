

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoMetadata(UniversalBaseModel):
    """
    Provides metadata for a video, including the start and end offsets for clipping and the frame rate.
    """

    end_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endOffset"),
        pydantic.Field(alias="endOffset", description="Optional. The end offset of the video."),
    ] = None
    """
    Optional. The end offset of the video.
    """

    fps: typing.Optional[float] = pydantic.Field(default=None)
    """
    Optional. The frame rate of the video sent to the model. If not specified, the default value is 1.0. The valid range is (0.0, 24.0].
    """

    start_offset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startOffset"),
        pydantic.Field(alias="startOffset", description="Optional. The start offset of the video."),
    ] = None
    """
    Optional. The start offset of the video.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
