

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsSounds(UniversalBaseModel):
    """
    Sound settings.
    """

    button_tone: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="buttonTone"),
        pydantic.Field(
            alias="buttonTone", description="A beep sounds when a function button or the navigation control is pressed."
        ),
    ] = None
    """
    A beep sounds when a function button or the navigation control is pressed.
    """

    play_sound_on_finish: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="playSoundOnFinish"),
        pydantic.Field(
            alias="playSoundOnFinish",
            description="An audible signal is sounded after automatic or manual termination of distillation.",
        ),
    ] = None
    """
    An audible signal is sounded after automatic or manual termination of distillation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
