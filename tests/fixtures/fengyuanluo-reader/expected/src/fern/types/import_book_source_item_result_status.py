

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportBookSourceItemResultStatus(enum.StrEnum):
    ADDED = "added"
    UPDATED = "updated"
    SKIPPED = "skipped"
    FAILED = "failed"

    def visit(
        self,
        added: typing.Callable[[], T_Result],
        updated: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImportBookSourceItemResultStatus.ADDED:
            return added()
        if self is ImportBookSourceItemResultStatus.UPDATED:
            return updated()
        if self is ImportBookSourceItemResultStatus.SKIPPED:
            return skipped()
        if self is ImportBookSourceItemResultStatus.FAILED:
            return failed()
