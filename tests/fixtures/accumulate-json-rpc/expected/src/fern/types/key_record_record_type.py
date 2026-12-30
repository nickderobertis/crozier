

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeyRecordRecordType(enum.StrEnum):
    KEY = "key"

    def visit(self, key: typing.Callable[[], T_Result]) -> T_Result:
        if self is KeyRecordRecordType.KEY:
            return key()
