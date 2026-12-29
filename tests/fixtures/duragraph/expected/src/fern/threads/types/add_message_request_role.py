

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AddMessageRequestRole(enum.StrEnum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AddMessageRequestRole.USER:
            return user()
        if self is AddMessageRequestRole.ASSISTANT:
            return assistant()
        if self is AddMessageRequestRole.SYSTEM:
            return system()
