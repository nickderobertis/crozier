

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExternalFinancialInstitutionIdentificationCodeZero(enum.StrEnum):
    BICFI = "BICFI"
    OTHER = "Other"

    def visit(self, bicfi: typing.Callable[[], T_Result], other: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeExternalFinancialInstitutionIdentificationCodeZero.BICFI:
            return bicfi()
        if self is AeExternalFinancialInstitutionIdentificationCodeZero.OTHER:
            return other()
