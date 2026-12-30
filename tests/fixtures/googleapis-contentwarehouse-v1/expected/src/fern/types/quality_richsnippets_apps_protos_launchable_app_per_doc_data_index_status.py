

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityRichsnippetsAppsProtosLaunchableAppPerDocDataIndexStatus(enum.StrEnum):
    DISCOVERED = "DISCOVERED"
    VALIDATED = "VALIDATED"

    def visit(self, discovered: typing.Callable[[], T_Result], validated: typing.Callable[[], T_Result]) -> T_Result:
        if self is QualityRichsnippetsAppsProtosLaunchableAppPerDocDataIndexStatus.DISCOVERED:
            return discovered()
        if self is QualityRichsnippetsAppsProtosLaunchableAppPerDocDataIndexStatus.VALIDATED:
            return validated()
