

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settings_program_eco import SettingsProgramEco


class SettingsProgram(UniversalBaseModel):
    """
    Program related settings.
    """

    eco: typing.Optional[SettingsProgramEco] = pydantic.Field(default=None)
    """
    ECO mode settings.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
