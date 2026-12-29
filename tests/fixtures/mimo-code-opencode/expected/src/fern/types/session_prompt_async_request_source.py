

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionPromptAsyncRequestSource(enum.StrEnum):
    USER = "user"
    SPAWN = "spawn"
    HOOK = "hook"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        spawn: typing.Callable[[], T_Result],
        hook: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionPromptAsyncRequestSource.USER:
            return user()
        if self is SessionPromptAsyncRequestSource.SPAWN:
            return spawn()
        if self is SessionPromptAsyncRequestSource.HOOK:
            return hook()
