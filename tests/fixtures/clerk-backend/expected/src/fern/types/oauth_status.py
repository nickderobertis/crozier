

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthStatus(enum.StrEnum):
    UNVERIFIED = "unverified"
    VERIFIED = "verified"
    FAILED = "failed"
    EXPIRED = "expired"
    TRANSFERABLE = "transferable"

    def visit(
        self,
        unverified: typing.Callable[[], T_Result],
        verified: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        transferable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthStatus.UNVERIFIED:
            return unverified()
        if self is OauthStatus.VERIFIED:
            return verified()
        if self is OauthStatus.FAILED:
            return failed()
        if self is OauthStatus.EXPIRED:
            return expired()
        if self is OauthStatus.TRANSFERABLE:
            return transferable()
