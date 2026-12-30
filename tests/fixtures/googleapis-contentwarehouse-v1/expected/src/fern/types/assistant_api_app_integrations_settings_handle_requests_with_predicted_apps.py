

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiAppIntegrationsSettingsHandleRequestsWithPredictedApps(enum.StrEnum):
    """
    Whether to enable Assistant to handle request with predicted apps.
    """

    UNSET = "UNSET"
    FALSE = "FALSE"
    TRUE = "TRUE"

    def visit(
        self,
        unset: typing.Callable[[], T_Result],
        false: typing.Callable[[], T_Result],
        true: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiAppIntegrationsSettingsHandleRequestsWithPredictedApps.UNSET:
            return unset()
        if self is AssistantApiAppIntegrationsSettingsHandleRequestsWithPredictedApps.FALSE:
            return false()
        if self is AssistantApiAppIntegrationsSettingsHandleRequestsWithPredictedApps.TRUE:
            return true()
