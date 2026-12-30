

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RenderStartResponseMode(enum.StrEnum):
    UPLOAD = "upload"
    NATIVE = "native"

    def visit(self, upload: typing.Callable[[], T_Result], native: typing.Callable[[], T_Result]) -> T_Result:
        if self is RenderStartResponseMode.UPLOAD:
            return upload()
        if self is RenderStartResponseMode.NATIVE:
            return native()
