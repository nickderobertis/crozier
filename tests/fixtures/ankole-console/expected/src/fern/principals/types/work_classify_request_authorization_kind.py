

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class WorkClassifyRequestAuthorizationKind(enum.StrEnum):
    HUMAN = "human"
    SERVICE = "service"

    def visit(self, human: typing.Callable[[], T_Result], service: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkClassifyRequestAuthorizationKind.HUMAN:
            return human()
        if self is WorkClassifyRequestAuthorizationKind.SERVICE:
            return service()
