

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_md5 import (
    ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5,
)
from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_sha1 import (
    ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1,
)


class ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithm(
    UniversalBaseModel
):
    md5: typing.Optional[
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5
    ] = None
    sha1: typing.Optional[
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
