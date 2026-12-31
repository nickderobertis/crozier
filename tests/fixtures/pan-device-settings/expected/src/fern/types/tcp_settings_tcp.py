

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tcp_settings_tcp_asymmetric_path import TcpSettingsTcpAsymmetricPath
from .tcp_settings_tcp_siptcp_cleartext_proxy import TcpSettingsTcpSiptcpCleartextProxy
from .tcp_settings_tcp_urgent_data import TcpSettingsTcpUrgentData


class TcpSettingsTcp(UniversalBaseModel):
    bypass_exceed_oo_queue: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Forward segments exceeding TCP out-of-order queue?
    """

    allow_challenge_ack: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allow arbitrary ACK in response to SYN?
    """

    check_timestamp_option: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Drop segments with null timestamp option?
    """

    asymmetric_path: typing.Optional[TcpSettingsTcpAsymmetricPath] = pydantic.Field(default=None)
    """
    Asymmetric path action
    """

    urgent_data: typing.Optional[TcpSettingsTcpUrgentData] = pydantic.Field(default=None)
    """
    Urgent data flag action
    """

    drop_zero_flag: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Drop segments without flag?
    """

    strip_mptcp_option: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Strip MPTCP option?
    """

    siptcp_cleartext_proxy: typing.Optional[TcpSettingsTcpSiptcpCleartextProxy] = pydantic.Field(default=None)
    """
    SIP TCP cleartext action (`'0'` = Always Off, `'1'` = Always Enabled, `'2'` = Automatically enable proxy when needed)
    """

    tcp_retransmit_scan: typing.Optional[bool] = pydantic.Field(default=None)
    """
    TCP retransmit scan?
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
