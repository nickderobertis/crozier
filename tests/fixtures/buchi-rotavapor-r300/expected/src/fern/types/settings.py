

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settings_cooling import SettingsCooling
from .settings_display import SettingsDisplay
from .settings_heating import SettingsHeating
from .settings_lift import SettingsLift
from .settings_network import SettingsNetwork
from .settings_program import SettingsProgram
from .settings_rotation import SettingsRotation
from .settings_sounds import SettingsSounds
from .settings_vacuum import SettingsVacuum


class Settings(UniversalBaseModel):
    """
    Device settings.
    """

    network: typing.Optional[SettingsNetwork] = pydantic.Field(default=None)
    """
    Network settings.
    """

    display: typing.Optional[SettingsDisplay] = pydantic.Field(default=None)
    """
    Interface display settings.
    """

    sounds: typing.Optional[SettingsSounds] = pydantic.Field(default=None)
    """
    Sound settings.
    """

    vacuum: typing.Optional[SettingsVacuum] = pydantic.Field(default=None)
    """
    Vacuum related settings.
    """

    rotation: typing.Optional[SettingsRotation] = pydantic.Field(default=None)
    """
    Rotation related settings.
    """

    heating: typing.Optional[SettingsHeating] = pydantic.Field(default=None)
    """
    Heating related settings.
    """

    cooling: typing.Optional[SettingsCooling] = pydantic.Field(default=None)
    """
    Cooling related settings.
    """

    lift: typing.Optional[SettingsLift] = pydantic.Field(default=None)
    """
    Lift related settings.
    """

    program: typing.Optional[SettingsProgram] = pydantic.Field(default=None)
    """
    Program related settings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
