

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType(enum.StrEnum):
    REGULAR = "regular"
    MOP = "mop"

    def visit(self, regular: typing.Callable[[], T_Result], mop: typing.Callable[[], T_Result]) -> T_Result:
        if (
            self
            is GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType.REGULAR
        ):
            return regular()
        if self is GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType.MOP:
            return mop()
