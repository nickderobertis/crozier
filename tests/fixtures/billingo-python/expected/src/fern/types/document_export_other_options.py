

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentExportOtherOptions(enum.StrEnum):
    ALL = "all"
    EXPIRED = "expired"
    OUTSTANDING = "outstanding"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        outstanding: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentExportOtherOptions.ALL:
            return all_()
        if self is DocumentExportOtherOptions.EXPIRED:
            return expired()
        if self is DocumentExportOtherOptions.OUTSTANDING:
            return outstanding()
