

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkspaceAiCreditsResponseBalanceScope(enum.StrEnum):
    USER = "user"
    WORKSPACE = "workspace"

    def visit(self, user: typing.Callable[[], T_Result], workspace: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkspaceAiCreditsResponseBalanceScope.USER:
            return user()
        if self is WorkspaceAiCreditsResponseBalanceScope.WORKSPACE:
            return workspace()
