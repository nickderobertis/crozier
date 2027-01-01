

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThrottlingPolicyQuotaPolicyType(enum.StrEnum):
    """
    Default quota limit type
    """

    REQUESTCOUNT = "REQUESTCOUNT"
    BANDWIDTHVOLUME = "BANDWIDTHVOLUME"

    def visit(
        self, requestcount: typing.Callable[[], T_Result], bandwidthvolume: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ThrottlingPolicyQuotaPolicyType.REQUESTCOUNT:
            return requestcount()
        if self is ThrottlingPolicyQuotaPolicyType.BANDWIDTHVOLUME:
            return bandwidthvolume()
