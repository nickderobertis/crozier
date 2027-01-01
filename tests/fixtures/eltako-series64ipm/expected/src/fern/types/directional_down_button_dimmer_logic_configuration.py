

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .directional_down_button_dimmer_logic_configuration_slumber_extension import (
    DirectionalDownButtonDimmerLogicConfigurationSlumberExtension,
)


class DirectionalDownButtonDimmerLogicConfiguration(UniversalBaseModel):
    """
    With the directional down button, the light dims down till it is off by briefly pressing the button./nLong button presses dim the device towards the minimumBrightness./nThe only supported extension is the slumberExtension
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

    slumber_extension: typing_extensions.Annotated[
        typing.Optional[DirectionalDownButtonDimmerLogicConfigurationSlumberExtension],
        FieldMetadata(alias="slumberExtension"),
        pydantic.Field(
            alias="slumberExtension",
            description="This attribute is used to configure the slumber function./nThis function is triggered when the dimmer is on and the user performs a double click action./nThe dimmer will dim towards the desired targetBrightness with the provided dimDuration",
        ),
    ] = None
    """
    This attribute is used to configure the slumber function./nThis function is triggered when the dimmer is on and the user performs a double click action./nThe dimmer will dim towards the desired targetBrightness with the provided dimDuration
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
