

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OtpStatus(enum.StrEnum):
    UNVERIFIED = "unverified"
    VERIFIED = "verified"
    FAILED = "failed"
    EXPIRED = "expired"

    def visit(
        self,
        unverified: typing.Callable[[], T_Result],
        verified: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OtpStatus.UNVERIFIED:
            return unverified()
        if self is OtpStatus.VERIFIED:
            return verified()
        if self is OtpStatus.FAILED:
            return failed()
        if self is OtpStatus.EXPIRED:
            return expired()
