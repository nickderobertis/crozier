

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .general_settings_general_setting_management import GeneralSettingsGeneralSettingManagement


class GeneralSettingsGeneralSetting(UniversalBaseModel):
    management: typing.Optional[GeneralSettingsGeneralSettingManagement] = None
    auto_mac_detect: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Use hypervisor assigned MAC addresses
    """

    tunnel_acceleration: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Tunnel acceleration
    """

    fail_open: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Fail open
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
