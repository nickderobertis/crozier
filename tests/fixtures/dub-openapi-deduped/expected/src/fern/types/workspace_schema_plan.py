

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkspaceSchemaPlan(enum.StrEnum):
    """
    The plan of the workspace.
    """

    FREE = "free"
    PRO = "pro"
    BUSINESS = "business"
    BUSINESS_PLUS = "business plus"
    BUSINESS_EXTRA = "business extra"
    BUSINESS_MAX = "business max"
    ENTERPRISE = "enterprise"

    def visit(
        self,
        free: typing.Callable[[], T_Result],
        pro: typing.Callable[[], T_Result],
        business: typing.Callable[[], T_Result],
        business_plus: typing.Callable[[], T_Result],
        business_extra: typing.Callable[[], T_Result],
        business_max: typing.Callable[[], T_Result],
        enterprise: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkspaceSchemaPlan.FREE:
            return free()
        if self is WorkspaceSchemaPlan.PRO:
            return pro()
        if self is WorkspaceSchemaPlan.BUSINESS:
            return business()
        if self is WorkspaceSchemaPlan.BUSINESS_PLUS:
            return business_plus()
        if self is WorkspaceSchemaPlan.BUSINESS_EXTRA:
            return business_extra()
        if self is WorkspaceSchemaPlan.BUSINESS_MAX:
            return business_max()
        if self is WorkspaceSchemaPlan.ENTERPRISE:
            return enterprise()
