

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ProxyImageRequestDecodeMode(enum.StrEnum):
    COVER = "cover"
    CONTENT = "content"

    def visit(self, cover: typing.Callable[[], T_Result], content: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProxyImageRequestDecodeMode.COVER:
            return cover()
        if self is ProxyImageRequestDecodeMode.CONTENT:
            return content()
