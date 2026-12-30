

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoModalDialogEventType(enum.StrEnum):
    CONFIRM = "CONFIRM"
    PROMPT = "PROMPT"
    ALERT = "ALERT"

    def visit(
        self,
        confirm: typing.Callable[[], T_Result],
        prompt: typing.Callable[[], T_Result],
        alert: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoModalDialogEventType.CONFIRM:
            return confirm()
        if self is HtmlrenderWebkitHeadlessProtoModalDialogEventType.PROMPT:
            return prompt()
        if self is HtmlrenderWebkitHeadlessProtoModalDialogEventType.ALERT:
            return alert()
