

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkerEnvItemKind(enum.StrEnum):
    DECLARED = "declared"
    CUSTOM = "custom"

    def visit(self, declared: typing.Callable[[], T_Result], custom: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkerEnvItemKind.DECLARED:
            return declared()
        if self is WorkerEnvItemKind.CUSTOM:
            return custom()
