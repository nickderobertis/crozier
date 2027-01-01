

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CapabilityVersionPolicyAllowedVersionsItemStatus(enum.StrEnum):
    ACTIVE = "active"
    DEPRECATED = "deprecated"
    BLOCKED = "blocked"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CapabilityVersionPolicyAllowedVersionsItemStatus.ACTIVE:
            return active()
        if self is CapabilityVersionPolicyAllowedVersionsItemStatus.DEPRECATED:
            return deprecated()
        if self is CapabilityVersionPolicyAllowedVersionsItemStatus.BLOCKED:
            return blocked()
