

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BuildInfoChannel(enum.StrEnum):
    STABLE = "stable"
    BETA = "beta"
    DEVELOPMENT = "development"

    def visit(
        self,
        stable: typing.Callable[[], T_Result],
        beta: typing.Callable[[], T_Result],
        development: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BuildInfoChannel.STABLE:
            return stable()
        if self is BuildInfoChannel.BETA:
            return beta()
        if self is BuildInfoChannel.DEVELOPMENT:
            return development()
