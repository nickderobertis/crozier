

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VerificationStatus(enum.StrEnum):
    BIT_EXACT = "bit_exact"
    MISMATCH = "mismatch"
    NOT_RUN = "not_run"

    def visit(
        self,
        bit_exact: typing.Callable[[], T_Result],
        mismatch: typing.Callable[[], T_Result],
        not_run: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VerificationStatus.BIT_EXACT:
            return bit_exact()
        if self is VerificationStatus.MISMATCH:
            return mismatch()
        if self is VerificationStatus.NOT_RUN:
            return not_run()
