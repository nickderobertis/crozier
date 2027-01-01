

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key import (
    ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey,
)


class ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKey(UniversalBaseModel):
    symmetric_key: ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
