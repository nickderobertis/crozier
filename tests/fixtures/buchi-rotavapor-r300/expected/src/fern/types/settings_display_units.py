

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settings_display_units_pressure import SettingsDisplayUnitsPressure
from .settings_display_units_temperature import SettingsDisplayUnitsTemperature


class SettingsDisplayUnits(UniversalBaseModel):
    """
    Choice of units for Interface display.
    """

    temperature: typing.Optional[SettingsDisplayUnitsTemperature] = pydantic.Field(default=None)
    """
    Choice of unit for indication of temperatures.
    """

    pressure: typing.Optional[SettingsDisplayUnitsPressure] = pydantic.Field(default=None)
    """
    Choice of unit for indication of (negative) pressure.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
