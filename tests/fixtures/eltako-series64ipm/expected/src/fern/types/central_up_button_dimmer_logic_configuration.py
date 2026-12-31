

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CentralUpButtonDimmerLogicConfiguration(UniversalBaseModel):
    """
    With the central up button, the light always dims up to the maximumBrightness by pressing the button./nThere are no extensions supported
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
