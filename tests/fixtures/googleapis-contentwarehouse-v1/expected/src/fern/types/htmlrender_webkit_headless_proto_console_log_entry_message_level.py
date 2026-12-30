

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel(enum.StrEnum):
    """
    message level
    """

    TIP_MESSAGE_LEVEL = "TIP_MESSAGE_LEVEL"
    DEBUG_MESSAGE_LEVEL = "DEBUG_MESSAGE_LEVEL"
    LOG_MESSAGE_LEVEL = "LOG_MESSAGE_LEVEL"
    INFO_MESSAGE_LEVEL = "INFO_MESSAGE_LEVEL"
    WARNING_MESSAGE_LEVEL = "WARNING_MESSAGE_LEVEL"
    ERROR_MESSAGE_LEVEL = "ERROR_MESSAGE_LEVEL"

    def visit(
        self,
        tip_message_level: typing.Callable[[], T_Result],
        debug_message_level: typing.Callable[[], T_Result],
        log_message_level: typing.Callable[[], T_Result],
        info_message_level: typing.Callable[[], T_Result],
        warning_message_level: typing.Callable[[], T_Result],
        error_message_level: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel.TIP_MESSAGE_LEVEL:
            return tip_message_level()
        if self is HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel.DEBUG_MESSAGE_LEVEL:
            return debug_message_level()
        if self is HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel.LOG_MESSAGE_LEVEL:
            return log_message_level()
        if self is HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel.INFO_MESSAGE_LEVEL:
            return info_message_level()
        if self is HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel.WARNING_MESSAGE_LEVEL:
            return warning_message_level()
        if self is HtmlrenderWebkitHeadlessProtoConsoleLogEntryMessageLevel.ERROR_MESSAGE_LEVEL:
            return error_message_level()
