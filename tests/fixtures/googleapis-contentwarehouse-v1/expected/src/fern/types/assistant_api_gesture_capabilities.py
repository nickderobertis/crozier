

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiGestureCapabilities(UniversalBaseModel):
    """
    The gesture capabilities related to Selina. Next ID: 4
    """

    gesture_sensing: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="gestureSensing"),
        pydantic.Field(
            alias="gestureSensing",
            description="Whether Gesture is supported. When false, override the value for tap and omniswipe.",
        ),
    ] = None
    """
    Whether Gesture is supported. When false, override the value for tap and omniswipe.
    """

    omniswipe_gesture_capable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="omniswipeGestureCapable"),
        pydantic.Field(alias="omniswipeGestureCapable", description="Whether omniswipe is supported"),
    ] = None
    """
    Whether omniswipe is supported
    """

    tap_gesture_capable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="tapGestureCapable"),
        pydantic.Field(alias="tapGestureCapable", description="Whether tap is supported"),
    ] = None
    """
    Whether tap is supported
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
