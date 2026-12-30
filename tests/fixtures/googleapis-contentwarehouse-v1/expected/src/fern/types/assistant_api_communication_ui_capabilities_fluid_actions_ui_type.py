

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCommunicationUiCapabilitiesFluidActionsUiType(enum.StrEnum):
    DEFAULT = "DEFAULT"
    SIMPLIFIED = "SIMPLIFIED"

    def visit(self, default: typing.Callable[[], T_Result], simplified: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantApiCommunicationUiCapabilitiesFluidActionsUiType.DEFAULT:
            return default()
        if self is AssistantApiCommunicationUiCapabilitiesFluidActionsUiType.SIMPLIFIED:
            return simplified()
