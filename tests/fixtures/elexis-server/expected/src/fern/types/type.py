

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Type(enum.StrEnum):
    ACQUIRE = "ACQUIRE"
    RELEASE = "RELEASE"
    INFO = "INFO"

    def visit(
        self,
        acquire: typing.Callable[[], T_Result],
        release: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Type.ACQUIRE:
            return acquire()
        if self is Type.RELEASE:
            return release()
        if self is Type.INFO:
            return info()
