

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IpConditionIpConditionType(enum.StrEnum):
    IP_RANGE = "IPRange"
    IP_SPECIFIC = "IPSpecific"

    def visit(self, ip_range: typing.Callable[[], T_Result], ip_specific: typing.Callable[[], T_Result]) -> T_Result:
        if self is IpConditionIpConditionType.IP_RANGE:
            return ip_range()
        if self is IpConditionIpConditionType.IP_SPECIFIC:
            return ip_specific()
