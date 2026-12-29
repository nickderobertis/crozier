

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SimplifiedApiRequestOutputType(enum.StrEnum):
    CHAT = "chat"
    TEXT = "text"
    ANY = "any"
    DEBUG = "debug"

    def visit(
        self,
        chat: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SimplifiedApiRequestOutputType.CHAT:
            return chat()
        if self is SimplifiedApiRequestOutputType.TEXT:
            return text()
        if self is SimplifiedApiRequestOutputType.ANY:
            return any()
        if self is SimplifiedApiRequestOutputType.DEBUG:
            return debug()
