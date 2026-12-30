

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LocalWwwInfoClusterHoursSource(enum.StrEnum):
    LOCAL = "LOCAL"
    EXTRACTED_ONPAGE = "EXTRACTED_ONPAGE"

    def visit(self, local: typing.Callable[[], T_Result], extracted_onpage: typing.Callable[[], T_Result]) -> T_Result:
        if self is LocalWwwInfoClusterHoursSource.LOCAL:
            return local()
        if self is LocalWwwInfoClusterHoursSource.EXTRACTED_ONPAGE:
            return extracted_onpage()
