

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settings_display_language import SettingsDisplayLanguage
from .settings_display_units import SettingsDisplayUnits


class SettingsDisplay(UniversalBaseModel):
    """
    Interface display settings.
    """

    language: typing.Optional[SettingsDisplayLanguage] = pydantic.Field(default=None)
    """
    Choice of language used for Interface display.
    """

    brightness: typing.Optional[int] = pydantic.Field(default=None)
    """
    Display illumination level in %
    """

    units: typing.Optional[SettingsDisplayUnits] = pydantic.Field(default=None)
    """
    Choice of units for Interface display.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
