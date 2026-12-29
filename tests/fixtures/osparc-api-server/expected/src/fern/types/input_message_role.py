

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InputMessageRole(enum.StrEnum):
    USER = "user"
    ASSISTANT = "assistant"
    DEVELOPER = "developer"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        developer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InputMessageRole.USER:
            return user()
        if self is InputMessageRole.ASSISTANT:
            return assistant()
        if self is InputMessageRole.DEVELOPER:
            return developer()
