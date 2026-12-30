

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesCalendarEventVisibility(enum.StrEnum):
    """
    Optional visibility of the event.
    """

    DEFAULT = "DEFAULT"
    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"
    CONFIDENTIAL = "CONFIDENTIAL"
    SECRET = "SECRET"
    SHADOW = "SHADOW"
    UNKNOWN = "UNKNOWN"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
        confidential: typing.Callable[[], T_Result],
        secret: typing.Callable[[], T_Result],
        shadow: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesCalendarEventVisibility.DEFAULT:
            return default()
        if self is AssistantApiCoreTypesCalendarEventVisibility.PUBLIC:
            return public()
        if self is AssistantApiCoreTypesCalendarEventVisibility.PRIVATE:
            return private()
        if self is AssistantApiCoreTypesCalendarEventVisibility.CONFIDENTIAL:
            return confidential()
        if self is AssistantApiCoreTypesCalendarEventVisibility.SECRET:
            return secret()
        if self is AssistantApiCoreTypesCalendarEventVisibility.SHADOW:
            return shadow()
        if self is AssistantApiCoreTypesCalendarEventVisibility.UNKNOWN:
            return unknown()
