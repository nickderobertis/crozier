

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_on_screen_text_feature import VideoContentSearchOnScreenTextFeature


class VideoContentSearchOcrText(UniversalBaseModel):
    """
    Contains OCR text, its start time and additional details about position/fonts
    """

    ocr_feature: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchOnScreenTextFeature],
        FieldMetadata(alias="ocrFeature"),
        pydantic.Field(
            alias="ocrFeature", description="Additional details about position/font/color etc. for the OCR text"
        ),
    ] = None
    """
    Additional details about position/font/color etc. for the OCR text
    """

    ocr_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ocrText"),
        pydantic.Field(alias="ocrText", description="The OCR recognized text label"),
    ] = None
    """
    The OCR recognized text label
    """

    time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeMs"),
        pydantic.Field(alias="timeMs", description="The time in ms at which the OCR text appears on the frame"),
    ] = None
    """
    The time in ms at which the OCR text appears on the frame
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
