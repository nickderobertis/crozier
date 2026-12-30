

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchAsrCaption(UniversalBaseModel):
    """
    Contains token-level information about ASR captions.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    The confidence score of the token: between 0 and 1.
    """

    duration_ms: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="durationMs"),
        pydantic.Field(alias="durationMs", description="The duration that the token is spoken for."),
    ] = None
    """
    The duration that the token is spoken for.
    """

    start_time_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startTimeMs"),
        pydantic.Field(
            alias="startTimeMs", description="The time in the video at which the token starts being spoken."
        ),
    ] = None
    """
    The time in the video at which the token starts being spoken.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The speech token.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
