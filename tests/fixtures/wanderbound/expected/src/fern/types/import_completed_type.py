

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportCompletedType(enum.StrEnum):
    IMPORT_COMPLETED = "import_completed"

    def visit(self, import_completed: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImportCompletedType.IMPORT_COMPLETED:
            return import_completed()
