

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_settings_services_dns_setting_servers_servers import ServiceSettingsServicesDnsSettingServersServers


class ServiceSettingsServicesDnsSettingServers(UniversalBaseModel):
    servers: ServiceSettingsServicesDnsSettingServersServers

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
