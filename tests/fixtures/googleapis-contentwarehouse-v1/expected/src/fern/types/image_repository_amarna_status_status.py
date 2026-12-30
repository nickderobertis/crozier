

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryAmarnaStatusStatus(enum.StrEnum):
    READY = "READY"
    REJECTED = "REJECTED"
    NOT_READY = "NOT_READY"
    DEPRECATED3 = "DEPRECATED_3"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        not_ready: typing.Callable[[], T_Result],
        deprecated3: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryAmarnaStatusStatus.READY:
            return ready()
        if self is ImageRepositoryAmarnaStatusStatus.REJECTED:
            return rejected()
        if self is ImageRepositoryAmarnaStatusStatus.NOT_READY:
            return not_ready()
        if self is ImageRepositoryAmarnaStatusStatus.DEPRECATED3:
            return deprecated3()
