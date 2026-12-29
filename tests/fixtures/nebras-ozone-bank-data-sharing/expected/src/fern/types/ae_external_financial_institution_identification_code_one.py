

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExternalFinancialInstitutionIdentificationCodeOne(enum.StrEnum):
    BICFI = "BICFI"
    OTHER = "OTHER"

    def visit(self, bicfi: typing.Callable[[], T_Result], other: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeExternalFinancialInstitutionIdentificationCodeOne.BICFI:
            return bicfi()
        if self is AeExternalFinancialInstitutionIdentificationCodeOne.OTHER:
            return other()
