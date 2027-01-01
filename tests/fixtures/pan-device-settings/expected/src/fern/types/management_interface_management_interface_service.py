

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ManagementInterfaceManagementInterfaceService(UniversalBaseModel):
    """
    Network services
    """

    disable_http: typing.Optional[bool] = pydantic.Field(default=None)
    """
    HTTP
    """

    disable_https: typing.Optional[bool] = pydantic.Field(default=None)
    """
    HTTPS
    """

    disable_telnet: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Telnet
    """

    disable_ssh: typing.Optional[bool] = pydantic.Field(default=None)
    """
    SSH
    """

    disable_icmp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Ping
    """

    disable_snmp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    SNMP
    """

    disable_userid_service: typing.Optional[bool] = pydantic.Field(default=None)
    """
    User-ID
    """

    disable_userid_syslog_listener_ssl: typing.Optional[bool] = pydantic.Field(default=None)
    """
    User-ID syslog listener over SSL
    """

    disable_userid_syslog_listener_udp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    User-ID syslog listener over UDP
    """

    disable_http_ocsp: typing.Optional[bool] = pydantic.Field(default=None)
    """
    HTTP OCSP
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
