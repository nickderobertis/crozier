

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DirectionalUpButtonDimmerLogicConfigurationLightAlarmExtension(UniversalBaseModel):
    """
    This attribute is used to configure the light alarm function./nThis function is triggered when the dimmer is off and the user performs a double click action
    """

    dim_duration: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dimDuration"),
        pydantic.Field(
            alias="dimDuration",
            description="Time im ms it takes for a full cylce dimming from 0% - 100%./nThis will be used to determine at which speed the dimmer should move towards the desired brightness value when activating the light alarm function",
        ),
    ] = None
    """
    Time im ms it takes for a full cylce dimming from 0% - 100%./nThis will be used to determine at which speed the dimmer should move towards the desired brightness value when activating the light alarm function
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean attribute to select whether this function is to be activated or not
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
