

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .scene_button_dimmer_logic_configuration_scene_value_override_extension import (
    SceneButtonDimmerLogicConfigurationSceneValueOverrideExtension,
)


class SceneButtonDimmerLogicConfiguration(UniversalBaseModel):
    """
    With the scene button, the light moves to a preset targetBrightness by pressing the button./nThe SceneValueOverrideExtension is supported in order to overwrite the targetBrightness which is used by the scene
    """

    dim_duration: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dimDuration"),
        pydantic.Field(
            alias="dimDuration",
            description="Time im milli-seconds it takes for a full cylce dimming from 0% - 100%./nThis will be used to determine at which speed the dimmer should move towards the maximum brightness value when long pressing the input device",
        ),
    ] = None
    """
    Time im milli-seconds it takes for a full cylce dimming from 0% - 100%./nThis will be used to determine at which speed the dimmer should move towards the maximum brightness value when long pressing the input device
    """

    scene_value_override_extension: typing_extensions.Annotated[
        typing.Optional[SceneButtonDimmerLogicConfigurationSceneValueOverrideExtension],
        FieldMetadata(alias="sceneValueOverrideExtension"),
        pydantic.Field(
            alias="sceneValueOverrideExtension",
            description="This extension is triggered when the user presses the button for at least 3 sec and maximum of 10 sec./nWhen triggered, the currently setup scene target brightness value attribute is overwritten with the currentBrightness characteristic value of the dimmer",
        ),
    ] = None
    """
    This extension is triggered when the user presses the button for at least 3 sec and maximum of 10 sec./nWhen triggered, the currently setup scene target brightness value attribute is overwritten with the currentBrightness characteristic value of the dimmer
    """

    target_brightness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="targetBrightness"),
        pydantic.Field(
            alias="targetBrightness",
            description="The desired targetBrightness to which the dimmer will go to after pressing the button",
        ),
    ] = None
    """
    The desired targetBrightness to which the dimmer will go to after pressing the button
    """

    turn_off_duration: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="turnOffDuration"),
        pydantic.Field(
            alias="turnOffDuration",
            description="Time in milli-seconds it takes for a full cycle dimming from 100% - 0%./nThis will be used to determine how fast the dimmer should turn off after clicking",
        ),
    ] = None
    """
    Time in milli-seconds it takes for a full cycle dimming from 100% - 0%./nThis will be used to determine how fast the dimmer should turn off after clicking
    """

    turn_on_duration: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="turnOnDuration"),
        pydantic.Field(
            alias="turnOnDuration",
            description="Time in milli-seconds it takes for a full cycle dimming from 0% - 100%./nThis will be used to determine how fast the dimmer should go to last brightness after clicking",
        ),
    ] = None
    """
    Time in milli-seconds it takes for a full cycle dimming from 0% - 100%./nThis will be used to determine how fast the dimmer should go to last brightness after clicking
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
