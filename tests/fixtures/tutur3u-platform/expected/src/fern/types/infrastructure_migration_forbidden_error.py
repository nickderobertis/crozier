

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InfrastructureMigrationForbiddenError(enum.StrEnum):
    FORBIDDEN = "Forbidden"

    def visit(self, forbidden: typing.Callable[[], T_Result]) -> T_Result:
        if self is InfrastructureMigrationForbiddenError.FORBIDDEN:
            return forbidden()
