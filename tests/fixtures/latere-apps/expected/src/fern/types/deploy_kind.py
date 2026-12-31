

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeployKind(enum.StrEnum):
    """
    The kind of the component that serves `/`.
    """

    STATIC = "static"
    SERVICE = "service"

    def visit(self, static: typing.Callable[[], T_Result], service: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeployKind.STATIC:
            return static()
        if self is DeployKind.SERVICE:
            return service()
