

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PumpModuleInfo(UniversalBaseModel):
    """
    Pump module information.
    """

    switch_on: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="switchOn"),
        pydantic.Field(alias="switchOn", description="Total number of active cycles."),
    ] = None
    """
    Total number of active cycles.
    """

    over_current: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="overCurrent"),
        pydantic.Field(alias="overCurrent", description="Number of over-current fault detections."),
    ] = None
    """
    Number of over-current fault detections.
    """

    max_current: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxCurrent"),
        pydantic.Field(alias="maxCurrent", description="Max current of the motor driver in Ampers"),
    ] = None
    """
    Max current of the motor driver in Ampers
    """

    max_temperature: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxTemperature"),
        pydantic.Field(alias="maxTemperature", description="Max temperature of the motor driver in Celsuis degrees"),
    ] = None
    """
    Max temperature of the motor driver in Celsuis degrees
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
