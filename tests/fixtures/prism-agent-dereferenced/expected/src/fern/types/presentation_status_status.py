

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PresentationStatusStatus(enum.StrEnum):
    """
    The current state of the proof presentation record.
    """

    REQUEST_PENDING = "RequestPending"
    REQUEST_SENT = "RequestSent"
    REQUEST_RECEIVED = "RequestReceived"
    REQUEST_REJECTED = "RequestRejected"
    PRESENTATION_PENDING = "PresentationPending"
    PRESENTATION_GENERATED = "PresentationGenerated"
    PRESENTATION_SENT = "PresentationSent"
    PRESENTATION_RECEIVED = "PresentationReceived"
    PRESENTATION_VERIFIED = "PresentationVerified"
    PRESENTATION_ACCEPTED = "PresentationAccepted"
    PRESENTATION_REJECTED = "PresentationRejected"
    PROBLEM_REPORT_PENDING = "ProblemReportPending"
    PROBLEM_REPORT_SENT = "ProblemReportSent"
    PROBLEM_REPORT_RECEIVED = "ProblemReportReceived"

    def visit(
        self,
        request_pending: typing.Callable[[], T_Result],
        request_sent: typing.Callable[[], T_Result],
        request_received: typing.Callable[[], T_Result],
        request_rejected: typing.Callable[[], T_Result],
        presentation_pending: typing.Callable[[], T_Result],
        presentation_generated: typing.Callable[[], T_Result],
        presentation_sent: typing.Callable[[], T_Result],
        presentation_received: typing.Callable[[], T_Result],
        presentation_verified: typing.Callable[[], T_Result],
        presentation_accepted: typing.Callable[[], T_Result],
        presentation_rejected: typing.Callable[[], T_Result],
        problem_report_pending: typing.Callable[[], T_Result],
        problem_report_sent: typing.Callable[[], T_Result],
        problem_report_received: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PresentationStatusStatus.REQUEST_PENDING:
            return request_pending()
        if self is PresentationStatusStatus.REQUEST_SENT:
            return request_sent()
        if self is PresentationStatusStatus.REQUEST_RECEIVED:
            return request_received()
        if self is PresentationStatusStatus.REQUEST_REJECTED:
            return request_rejected()
        if self is PresentationStatusStatus.PRESENTATION_PENDING:
            return presentation_pending()
        if self is PresentationStatusStatus.PRESENTATION_GENERATED:
            return presentation_generated()
        if self is PresentationStatusStatus.PRESENTATION_SENT:
            return presentation_sent()
        if self is PresentationStatusStatus.PRESENTATION_RECEIVED:
            return presentation_received()
        if self is PresentationStatusStatus.PRESENTATION_VERIFIED:
            return presentation_verified()
        if self is PresentationStatusStatus.PRESENTATION_ACCEPTED:
            return presentation_accepted()
        if self is PresentationStatusStatus.PRESENTATION_REJECTED:
            return presentation_rejected()
        if self is PresentationStatusStatus.PROBLEM_REPORT_PENDING:
            return problem_report_pending()
        if self is PresentationStatusStatus.PROBLEM_REPORT_SENT:
            return problem_report_sent()
        if self is PresentationStatusStatus.PROBLEM_REPORT_RECEIVED:
            return problem_report_received()
