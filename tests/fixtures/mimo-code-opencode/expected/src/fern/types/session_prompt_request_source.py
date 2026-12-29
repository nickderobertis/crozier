

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionPromptRequestSource(enum.StrEnum):
    USER = "user"
    SPAWN = "spawn"
    HOOK = "hook"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        spawn: typing.Callable[[], T_Result],
        hook: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionPromptRequestSource.USER:
            return user()
        if self is SessionPromptRequestSource.SPAWN:
            return spawn()
        if self is SessionPromptRequestSource.HOOK:
            return hook()
