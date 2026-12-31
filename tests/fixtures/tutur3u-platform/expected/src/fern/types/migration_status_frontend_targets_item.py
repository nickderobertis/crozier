

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MigrationStatusFrontendTargetsItem(enum.StrEnum):
    NEXT = "next"
    TANSTACK_START = "tanstack-start"

    def visit(self, next: typing.Callable[[], T_Result], tanstack_start: typing.Callable[[], T_Result]) -> T_Result:
        if self is MigrationStatusFrontendTargetsItem.NEXT:
            return next()
        if self is MigrationStatusFrontendTargetsItem.TANSTACK_START:
            return tanstack_start()
