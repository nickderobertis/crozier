

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiBackupRestoreRequestAllowUntrusted(enum.StrEnum):
    ONE = "1"
    TRUE = "true"

    def visit(self, one: typing.Callable[[], T_Result], true: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostApiBackupRestoreRequestAllowUntrusted.ONE:
            return one()
        if self is PostApiBackupRestoreRequestAllowUntrusted.TRUE:
            return true()
