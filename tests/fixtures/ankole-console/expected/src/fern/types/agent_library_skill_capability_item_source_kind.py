

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentLibrarySkillCapabilityItemSourceKind(enum.StrEnum):
    BUILTIN = "builtin"
    INSTALLED = "installed"

    def visit(self, builtin: typing.Callable[[], T_Result], installed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentLibrarySkillCapabilityItemSourceKind.BUILTIN:
            return builtin()
        if self is AgentLibrarySkillCapabilityItemSourceKind.INSTALLED:
            return installed()
