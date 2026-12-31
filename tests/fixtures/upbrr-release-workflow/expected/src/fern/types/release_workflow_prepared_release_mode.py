

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseWorkflowPreparedReleaseMode(enum.StrEnum):
    ALLOW = "allow"
    REQUIRE = "require"

    def visit(self, allow: typing.Callable[[], T_Result], require: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReleaseWorkflowPreparedReleaseMode.ALLOW:
            return allow()
        if self is ReleaseWorkflowPreparedReleaseMode.REQUIRE:
            return require()
