

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .general_settings_general_geo_location import GeneralSettingsGeneralGeoLocation
from .general_settings_general_locale import GeneralSettingsGeneralLocale
from .general_settings_general_setting import GeneralSettingsGeneralSetting


class GeneralSettingsGeneral(UniversalBaseModel):
    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    DNS domain
    """

    login_banner: typing.Optional[str] = pydantic.Field(default=None)
    """
    Logon banner
    """

    ack_login_banner: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Force admins to acknowledge login banner
    """

    ssl_tls_service_profile: typing.Optional[str] = pydantic.Field(default=None)
    """
    SSL/TLS service profile
    """

    locale: typing.Optional[GeneralSettingsGeneralLocale] = pydantic.Field(default=None)
    """
    Locale
    """

    geo_location: typing.Optional[GeneralSettingsGeneralGeoLocation] = pydantic.Field(default=None)
    """
    Geographic coordinates
    """

    timezone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Timezone
    """

    setting: typing.Optional[GeneralSettingsGeneralSetting] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
