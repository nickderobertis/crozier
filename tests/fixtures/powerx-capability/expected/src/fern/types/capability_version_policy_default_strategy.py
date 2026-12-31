

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CapabilityVersionPolicyDefaultStrategy(enum.StrEnum):
    LATEST_MINOR = "latest_minor"
    FIXED_MAJOR = "fixed_major"
    CUSTOM = "custom"

    def visit(
        self,
        latest_minor: typing.Callable[[], T_Result],
        fixed_major: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CapabilityVersionPolicyDefaultStrategy.LATEST_MINOR:
            return latest_minor()
        if self is CapabilityVersionPolicyDefaultStrategy.FIXED_MAJOR:
            return fixed_major()
        if self is CapabilityVersionPolicyDefaultStrategy.CUSTOM:
            return custom()
