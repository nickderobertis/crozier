

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSunriseFeaturesSupport(UniversalBaseModel):
    sunrise_simulation_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sunriseSimulationSupported"),
        pydantic.Field(
            alias="sunriseSimulationSupported",
            description="If true, the device can slowly brighten the screen and simulate sunrise experience. Alarms with sunrise field enabled can be set on this device.",
        ),
    ] = None
    """
    If true, the device can slowly brighten the screen and simulate sunrise experience. Alarms with sunrise field enabled can be set on this device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
