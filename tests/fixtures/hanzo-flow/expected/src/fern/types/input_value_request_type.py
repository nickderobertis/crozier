

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InputValueRequestType(enum.StrEnum):
    CHAT = "chat"
    TEXT = "text"
    ANY = "any"

    def visit(
        self,
        chat: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InputValueRequestType.CHAT:
            return chat()
        if self is InputValueRequestType.TEXT:
            return text()
        if self is InputValueRequestType.ANY:
            return any()
