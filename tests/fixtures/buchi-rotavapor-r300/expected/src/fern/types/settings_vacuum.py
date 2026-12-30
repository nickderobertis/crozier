

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsVacuum(UniversalBaseModel):
    """
    Vacuum related settings.
    """

    pressure_hysteresis: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pressureHysteresis"),
        pydantic.Field(
            alias="pressureHysteresis",
            description="Entry of figure for the maximum allowable difference between the actual vacuum and the specified figure before the vacuum pump switches on again.",
        ),
    ] = None
    """
    Entry of figure for the maximum allowable difference between the actual vacuum and the specified figure before the vacuum pump switches on again.
    """

    altitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    Altitude of location above mean sea level in meters
    """

    max_perm_pressure: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxPermPressure"),
        pydantic.Field(alias="maxPermPressure", description="Maximim pressure level present in the system."),
    ] = None
    """
    Maximim pressure level present in the system.
    """

    max_pump_output: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxPumpOutput"),
        pydantic.Field(alias="maxPumpOutput", description="Maximum pump speed in %"),
    ] = None
    """
    Maximum pump speed in %
    """

    vent_on_finish: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ventOnFinish"),
        pydantic.Field(
            alias="ventOnFinish", description="System is vented after automatic or manual termination of distillation."
        ),
    ] = None
    """
    System is vented after automatic or manual termination of distillation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
