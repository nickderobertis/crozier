

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsersVerifyTotpResponseCodeType(enum.StrEnum):
    TOTP = "totp"
    BACKUP_CODE = "backup_code"

    def visit(self, totp: typing.Callable[[], T_Result], backup_code: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsersVerifyTotpResponseCodeType.TOTP:
            return totp()
        if self is UsersVerifyTotpResponseCodeType.BACKUP_CODE:
            return backup_code()
