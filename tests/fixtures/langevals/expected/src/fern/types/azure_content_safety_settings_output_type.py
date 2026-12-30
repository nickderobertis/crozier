

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AzureContentSafetySettingsOutputType(enum.StrEnum):
    """
    The type of severity levels to return on the full 0-7 severity scale, it can be either the trimmed version with four values (0, 2, 4, 6 scores) or the whole range.
    """

    FOUR_SEVERITY_LEVELS = "FourSeverityLevels"
    EIGHT_SEVERITY_LEVELS = "EightSeverityLevels"

    def visit(
        self, four_severity_levels: typing.Callable[[], T_Result], eight_severity_levels: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AzureContentSafetySettingsOutputType.FOUR_SEVERITY_LEVELS:
            return four_severity_levels()
        if self is AzureContentSafetySettingsOutputType.EIGHT_SEVERITY_LEVELS:
            return eight_severity_levels()
