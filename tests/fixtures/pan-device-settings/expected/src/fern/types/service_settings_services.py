

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_settings_services_dns_setting import ServiceSettingsServicesDnsSetting
from .service_settings_services_ntp_servers import ServiceSettingsServicesNtpServers


class ServiceSettingsServices(UniversalBaseModel):
    dns_setting: typing.Optional[ServiceSettingsServicesDnsSetting] = None
    fqdn_refresh_time: typing.Optional[float] = None
    fqdn_stale_entry_timeout: typing.Optional[float] = None
    ntp_servers: typing.Optional[ServiceSettingsServicesNtpServers] = None
    update_server: typing.Optional[str] = None
    server_verification: typing.Optional[bool] = None
    secure_proxy_server: typing.Optional[str] = None
    secure_proxy_port: typing.Optional[float] = None
    secure_proxy_user: typing.Optional[str] = None
    secure_proxy_password: typing.Optional[str] = None
    lcaas_use_proxy: typing.Optional[bool] = None
    inline_cloud_proxy: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
