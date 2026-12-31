

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DirectionalUpButtonDimmerLogicConfigurationChildrenRoomExtension(UniversalBaseModel):
    """
    This attribute is used to configure the children room extension./nThis extension is triggered when the dimmer is off and the user performs a long press action
    """

    dim_duration: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dimDuration"),
        pydantic.Field(
            alias="dimDuration",
            description="Time im milli-seconds it takes for a full cylce dimming from 0% - 100%./nThis will be used to determine at which speed the dimmer should move towards the desired brightness value when activating the children room function",
        ),
    ] = None
    """
    Time im milli-seconds it takes for a full cylce dimming from 0% - 100%./nThis will be used to determine at which speed the dimmer should move towards the desired brightness value when activating the children room function
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean attribute to select whether this function is to be activated or not
    """

    target_brightness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="targetBrightness"),
        pydantic.Field(
            alias="targetBrightness",
            description="The desired targetBrightness to which the dimmer shall move towards after triggering the childrenRoomFunction",
        ),
    ] = None
    """
    The desired targetBrightness to which the dimmer shall move towards after triggering the childrenRoomFunction
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
