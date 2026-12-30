

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HomeGraphCommonRouteTargetType(enum.StrEnum):
    """
    Execution routing target.
    """

    UNSPECIFIED = "UNSPECIFIED"
    PARTNER_CLOUD = "PARTNER_CLOUD"
    LOCAL = "LOCAL"
    CHIP = "CHIP"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        partner_cloud: typing.Callable[[], T_Result],
        local: typing.Callable[[], T_Result],
        chip: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HomeGraphCommonRouteTargetType.UNSPECIFIED:
            return unspecified()
        if self is HomeGraphCommonRouteTargetType.PARTNER_CLOUD:
            return partner_cloud()
        if self is HomeGraphCommonRouteTargetType.LOCAL:
            return local()
        if self is HomeGraphCommonRouteTargetType.CHIP:
            return chip()
