

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type import (
    ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationType,
)


class ServiceSettingsServicesNtpServersSecondaryNtpServer(UniversalBaseModel):
    ntp_server_address: typing.Optional[str] = None
    authentication_type: typing.Optional[ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
