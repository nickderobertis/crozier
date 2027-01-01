

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SessionTimeoutsSessionTimeouts(UniversalBaseModel):
    timeout_default: typing.Optional[int] = pydantic.Field(default=None)
    """
    Default timeout (seconds)
    """

    timeout_discard_default: typing.Optional[int] = pydantic.Field(default=None)
    """
    Discard default (seconds)
    """

    timeout_discard_tcp: typing.Optional[int] = pydantic.Field(default=None)
    """
    Discard TCP (seconds)
    """

    timeout_discard_udp: typing.Optional[int] = pydantic.Field(default=None)
    """
    Discard UDP (seconds)
    """

    timeout_icmp: typing.Optional[int] = pydantic.Field(default=None)
    """
    ICMP (seconds)
    """

    timeout_scan: typing.Optional[int] = pydantic.Field(default=None)
    """
    Scan (seconds)
    """

    timeout_tcp: typing.Optional[int] = pydantic.Field(default=None)
    """
    TCP (seconds)
    """

    timeout_tcphandshake: typing.Optional[int] = pydantic.Field(default=None)
    """
    TCP handshake (seconds)
    """

    timeout_tcpinit: typing.Optional[int] = pydantic.Field(default=None)
    """
    TCP init (seconds)
    """

    timeout_tcp_half_closed: typing.Optional[int] = pydantic.Field(default=None)
    """
    TCP Half Closed (seconds)
    """

    timeout_tcp_time_wait: typing.Optional[int] = pydantic.Field(default=None)
    """
    TCP Time Wait (seconds)
    """

    timeout_tcp_unverified_rst: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unverified RST (seconds)
    """

    timeout_udp: typing.Optional[int] = pydantic.Field(default=None)
    """
    UDP (seconds)
    """

    timeout_captive_portal: typing.Optional[int] = pydantic.Field(default=None)
    """
    Captive Portal (seconds)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
