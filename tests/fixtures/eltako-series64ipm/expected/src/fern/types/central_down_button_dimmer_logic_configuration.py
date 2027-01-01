

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CentralDownButtonDimmerLogicConfiguration(UniversalBaseModel):
    """
    With the central down button, the light always dims down till it is off by pressing the button./nThere are no extensions supported
    """

    turn_off_duration: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="turnOffDuration"),
        pydantic.Field(
            alias="turnOffDuration",
            description="Time in milli-seconds it takes for a full cycle dimming from 0% - 100%./nThis will be used to determine how fast the dimmer should turn off after clicking",
        ),
    ] = None
    """
    Time in milli-seconds it takes for a full cycle dimming from 0% - 100%./nThis will be used to determine how fast the dimmer should turn off after clicking
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
