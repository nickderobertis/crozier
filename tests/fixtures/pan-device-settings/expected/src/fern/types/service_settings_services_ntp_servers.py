

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_settings_services_ntp_servers_primary_ntp_server import ServiceSettingsServicesNtpServersPrimaryNtpServer
from .service_settings_services_ntp_servers_secondary_ntp_server import (
    ServiceSettingsServicesNtpServersSecondaryNtpServer,
)


class ServiceSettingsServicesNtpServers(UniversalBaseModel):
    primary_ntp_server: typing.Optional[ServiceSettingsServicesNtpServersPrimaryNtpServer] = None
    secondary_ntp_server: typing.Optional[ServiceSettingsServicesNtpServersSecondaryNtpServer] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
