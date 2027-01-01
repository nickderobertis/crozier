

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_settings_session_settings_config import SessionSettingsSessionSettingsConfig
from .session_settings_session_settings_icmpv6rate_limit import SessionSettingsSessionSettingsIcmpv6RateLimit
from .session_settings_session_settings_jumbo_frame import SessionSettingsSessionSettingsJumboFrame
from .session_settings_session_settings_nat import SessionSettingsSessionSettingsNat
from .session_settings_session_settings_nat64 import SessionSettingsSessionSettingsNat64


class SessionSettingsSessionSettings(UniversalBaseModel):
    config: typing.Optional[SessionSettingsSessionSettingsConfig] = None
    icmpv6rate_limit: typing_extensions.Annotated[
        typing.Optional[SessionSettingsSessionSettingsIcmpv6RateLimit],
        FieldMetadata(alias="icmpv6_rate_limit"),
        pydantic.Field(alias="icmpv6_rate_limit", description="ICMPv6 rate limiting"),
    ] = None
    """
    ICMPv6 rate limiting
    """

    ipv6firewalling: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ipv6_firewalling"),
        pydantic.Field(alias="ipv6_firewalling", description="Enable IPv6 firewalling"),
    ] = None
    """
    Enable IPv6 firewalling
    """

    erspan: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable ERSPAN support
    """

    jumbo_frame: typing.Optional[SessionSettingsSessionSettingsJumboFrame] = pydantic.Field(default=None)
    """
    Enable jumbo frame support
    """

    dhcp_bcast_session_on: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable DHCP broadcast session
    """

    nat64: typing.Optional[SessionSettingsSessionSettingsNat64] = None
    nat: typing.Optional[SessionSettingsSessionSettingsNat] = None
    icmp_unreachable_rate: typing.Optional[float] = pydantic.Field(default=None)
    """
    ICMP unreachable packet rate (per second)
    """

    accelerated_aging_enable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable accelerated aging
    """

    accelerated_aging_threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    Accelerated aging threshold
    """

    accelerated_aging_scaling_factor: typing.Optional[float] = pydantic.Field(default=None)
    """
    Accelerated aging scaling factor
    """

    packet_buffer_protection_enable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable packet buffer protection
    """

    packet_buffer_protection_monitor_only: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Packet buffer protection monitor only
    """

    packet_buffer_protection_alert: typing.Optional[int] = pydantic.Field(default=None)
    """
    Alert (%)
    """

    packet_buffer_protection_activate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Activate (%)
    """

    packet_buffer_protection_block_countdown: typing.Optional[float] = pydantic.Field(default=None)
    """
    Block countdown threshold (%)
    """

    packet_buffer_protection_block_hold_time: typing.Optional[float] = pydantic.Field(default=None)
    """
    Block hold time (seconds)
    """

    packet_buffer_protection_block_duration_time: typing.Optional[float] = pydantic.Field(default=None)
    """
    Block duration (seconds)
    """

    packet_buffer_protection_use_latency: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enabled latency-based activation
    """

    packet_buffer_protection_latency_alert: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latency alert (milliseconds)
    """

    packet_buffer_protection_latency_activate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latency activate (milliseconds)
    """

    packet_buffer_protection_latency_max_tolerate: typing.Optional[float] = pydantic.Field(default=None)
    """
    Latency max tolerate (milliseconds)
    """

    packet_buffer_protection_latency_block_countdown: typing.Optional[float] = pydantic.Field(default=None)
    """
    Block countdown threshold (milliseconds)
    """

    multicast_route_setup_buffering: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Multicast route setup buffering
    """

    max_pending_mcast_pkts_per_session: typing.Optional[float] = pydantic.Field(default=None)
    """
    Multicast route setup buffer size
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
