

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchTokenTimingInfo(UniversalBaseModel):
    """
    Token level timing information for ASR spans. This is expected to be extracted from PseudoVideoData in the CDoc. Next ID: 5
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Generated from th PseudoVideoData Timestamp Confidence field, which is quantized values in range 0-127. To convert to range 0-1 this field divides the PseudoVideoData Timestamp Confidence field by 127.
    """

    duration_ms: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="durationMs"), pydantic.Field(alias="durationMs")
    ] = None
    start_ms: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="startMs"), pydantic.Field(alias="startMs")
    ] = None
    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Should be a single token.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
