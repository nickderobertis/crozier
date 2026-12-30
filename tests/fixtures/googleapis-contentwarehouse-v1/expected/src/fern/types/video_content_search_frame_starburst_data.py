

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_frame_starburst_data_sb_version import VideoContentSearchFrameStarburstDataSbVersion


class VideoContentSearchFrameStarburstData(UniversalBaseModel):
    """
    Starburst frame-level dense data.
    """

    dense_vector: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="denseVector"),
        pydantic.Field(alias="denseVector", description="Raw float feature vector of the starburst representation."),
    ] = None
    """
    Raw float feature vector of the starburst representation.
    """

    sb_version: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchFrameStarburstDataSbVersion],
        FieldMetadata(alias="sbVersion"),
        pydantic.Field(
            alias="sbVersion",
            description="Starburst version. Possible values are: STARBURST_TEXT_V4 STARBURST_TEXT_V4_5 STARBURST_TEXT_V4_PLC STARBURST_TEXT_V5",
        ),
    ] = None
    """
    Starburst version. Possible values are: STARBURST_TEXT_V4 STARBURST_TEXT_V4_5 STARBURST_TEXT_V4_PLC STARBURST_TEXT_V5
    """

    timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timestampMs"),
        pydantic.Field(alias="timestampMs", description="Timestamp in milliseconds for this frame."),
    ] = None
    """
    Timestamp in milliseconds for this frame.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
