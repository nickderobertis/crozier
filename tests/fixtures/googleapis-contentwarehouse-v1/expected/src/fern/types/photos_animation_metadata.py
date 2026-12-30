

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosAnimationMetadata(UniversalBaseModel):
    duration_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="durationMs"),
        pydantic.Field(
            alias="durationMs",
            description="The duration of the animation or movie (not including any looping), in milliseconds. If there is only a single frame (and thus not animated), the duration will be 0.",
        ),
    ] = None
    """
    The duration of the animation or movie (not including any looping), in milliseconds. If there is only a single frame (and thus not animated), the duration will be 0.
    """

    loop_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="loopCount"),
        pydantic.Field(
            alias="loopCount",
            description="The number of times the animation plays. If 0, the animation will loop indefinitely. If positive, this number includes the initial playthrough. For example, a value of 3 means that each frame is shown 3 times.",
        ),
    ] = None
    """
    The number of times the animation plays. If 0, the animation will loop indefinitely. If positive, this number includes the initial playthrough. For example, a value of 3 means that each frame is shown 3 times.
    """

    num_frames: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numFrames"), pydantic.Field(alias="numFrames")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
