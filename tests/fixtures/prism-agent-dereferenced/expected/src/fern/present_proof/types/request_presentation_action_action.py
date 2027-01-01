

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RequestPresentationActionAction(enum.StrEnum):
    """
    The action to perform on the proof presentation record.
    """

    REQUEST_ACCEPT = "request-accept"
    REQUEST_REJECT = "request-reject"
    PRESENTATION_ACCEPT = "presentation-accept"
    PRESENTATION_REJECT = "presentation-reject"

    def visit(
        self,
        request_accept: typing.Callable[[], T_Result],
        request_reject: typing.Callable[[], T_Result],
        presentation_accept: typing.Callable[[], T_Result],
        presentation_reject: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RequestPresentationActionAction.REQUEST_ACCEPT:
            return request_accept()
        if self is RequestPresentationActionAction.REQUEST_REJECT:
            return request_reject()
        if self is RequestPresentationActionAction.PRESENTATION_ACCEPT:
            return presentation_accept()
        if self is RequestPresentationActionAction.PRESENTATION_REJECT:
            return presentation_reject()
