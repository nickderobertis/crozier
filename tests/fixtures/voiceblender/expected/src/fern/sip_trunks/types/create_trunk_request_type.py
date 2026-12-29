

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateTrunkRequestType(enum.StrEnum):
    """
    Trunk type discriminator. Only `sip_register` is implemented today; `ip_ip` is reserved and returns 501.
    """

    SIP_REGISTER = "sip_register"
    IP_IP = "ip_ip"

    def visit(self, sip_register: typing.Callable[[], T_Result], ip_ip: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateTrunkRequestType.SIP_REGISTER:
            return sip_register()
        if self is CreateTrunkRequestType.IP_IP:
            return ip_ip()
