

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_log_level import ConfigurationLogLevel
from .configuration_mqtt import ConfigurationMqtt
from .configuration_network_advertisement import ConfigurationNetworkAdvertisement
from .configuration_ntp_client import ConfigurationNtpClient
from .configuration_oobe import ConfigurationOobe
from .configuration_robot import ConfigurationRobot
from .configuration_updater import ConfigurationUpdater
from .configuration_valetudo import ConfigurationValetudo
from .configuration_webserver import ConfigurationWebserver


class Configuration(UniversalBaseModel):
    embedded: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not Valetudo is running on the robot itself.
    Determines if we can do FS access and more.
    """

    robot: typing.Optional[ConfigurationRobot] = None
    webserver: typing.Optional[ConfigurationWebserver] = None
    mqtt: typing.Optional[ConfigurationMqtt] = None
    ntp_client: typing_extensions.Annotated[
        typing.Optional[ConfigurationNtpClient], FieldMetadata(alias="ntpClient"), pydantic.Field(alias="ntpClient")
    ] = None
    network_advertisement: typing_extensions.Annotated[
        typing.Optional[ConfigurationNetworkAdvertisement],
        FieldMetadata(alias="networkAdvertisement"),
        pydantic.Field(alias="networkAdvertisement"),
    ] = None
    updater: typing.Optional[ConfigurationUpdater] = None
    timers: typing.Optional[typing.Dict[str, typing.Any]] = None
    log_level: typing_extensions.Annotated[
        typing.Optional[ConfigurationLogLevel], FieldMetadata(alias="logLevel"), pydantic.Field(alias="logLevel")
    ] = None
    debug: typing.Optional[typing.Dict[str, typing.Any]] = None
    oobe: typing.Optional[ConfigurationOobe] = pydantic.Field(default=None)
    """
    Everything related to the Out-of-box experience
    """

    valetudo: typing.Optional[ConfigurationValetudo] = None
    version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_version"),
        pydantic.Field(alias="_version", description="Used for migration purposes"),
    ] = None
    """
    Used for migration purposes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
