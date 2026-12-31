

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .directional_up_button_dimmer_logic_configuration_children_room_extension import (
    DirectionalUpButtonDimmerLogicConfigurationChildrenRoomExtension,
)
from .directional_up_button_dimmer_logic_configuration_light_alarm_extension import (
    DirectionalUpButtonDimmerLogicConfigurationLightAlarmExtension,
)


class DirectionalUpButtonDimmerLogicConfiguration(UniversalBaseModel):
    """
    With the directional up button, the light dims up to the stored targetBrightness by briefly pressing the button./nLong button presses dim the device further towards the maximumBrightness./nSupported extensions are childrenRoomExtension and lightAlarmExtension
    """

    children_room_extension: typing_extensions.Annotated[
        typing.Optional[DirectionalUpButtonDimmerLogicConfigurationChildrenRoomExtension],
        FieldMetadata(alias="childrenRoomExtension"),
        pydantic.Field(
            alias="childrenRoomExtension",
            description="This attribute is used to configure the children room extension./nThis extension is triggered when the dimmer is off and the user performs a long press action",
        ),
    ] = None
    """
    This attribute is used to configure the children room extension./nThis extension is triggered when the dimmer is off and the user performs a long press action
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

    light_alarm_extension: typing_extensions.Annotated[
        typing.Optional[DirectionalUpButtonDimmerLogicConfigurationLightAlarmExtension],
        FieldMetadata(alias="lightAlarmExtension"),
        pydantic.Field(
            alias="lightAlarmExtension",
            description="This attribute is used to configure the light alarm function./nThis function is triggered when the dimmer is off and the user performs a double click action",
        ),
    ] = None
    """
    This attribute is used to configure the light alarm function./nThis function is triggered when the dimmer is off and the user performs a double click action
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
