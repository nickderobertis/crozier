

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccountRecordRecordType(enum.StrEnum):
    ACCOUNT = "account"

    def visit(self, account: typing.Callable[[], T_Result]) -> T_Result:
        if self is AccountRecordRecordType.ACCOUNT:
            return account()
