

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConflictErrorBodyCode(enum.StrEnum):
    UNTRUSTED_BACKUP = "untrusted_backup"

    def visit(self, untrusted_backup: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConflictErrorBodyCode.UNTRUSTED_BACKUP:
            return untrusted_backup()
