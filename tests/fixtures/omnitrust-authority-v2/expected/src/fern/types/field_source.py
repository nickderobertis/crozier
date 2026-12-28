

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FieldSource(enum.StrEnum):
    CSR = "csr"
    PLATFORM = "platform"
    CSR_THEN_PLATFORM = "csrThenPlatform"

    def visit(
        self,
        csr: typing.Callable[[], T_Result],
        platform: typing.Callable[[], T_Result],
        csr_then_platform: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FieldSource.CSR:
            return csr()
        if self is FieldSource.PLATFORM:
            return platform()
        if self is FieldSource.CSR_THEN_PLATFORM:
            return csr_then_platform()
