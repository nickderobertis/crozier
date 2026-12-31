

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectionState(enum.StrEnum):
    """
    The current state of the connection protocol execution.
    """

    INVITATION_GENERATED = "InvitationGenerated"
    INVITATION_RECEIVED = "InvitationReceived"
    CONNECTION_REQUEST_PENDING = "ConnectionRequestPending"
    CONNECTION_REQUEST_SENT = "ConnectionRequestSent"
    CONNECTION_REQUEST_RECEIVED = "ConnectionRequestReceived"
    CONNECTION_RESPONSE_PENDING = "ConnectionResponsePending"
    CONNECTION_RESPONSE_SENT = "ConnectionResponseSent"
    CONNECTION_RESPONSE_RECEIVED = "ConnectionResponseReceived"
    PROBLEM_REPORT_PENDING = "ProblemReportPending"
    PROBLEM_REPORT_SENT = "ProblemReportSent"
    PROBLEM_REPORT_RECEIVED = "ProblemReportReceived"

    def visit(
        self,
        invitation_generated: typing.Callable[[], T_Result],
        invitation_received: typing.Callable[[], T_Result],
        connection_request_pending: typing.Callable[[], T_Result],
        connection_request_sent: typing.Callable[[], T_Result],
        connection_request_received: typing.Callable[[], T_Result],
        connection_response_pending: typing.Callable[[], T_Result],
        connection_response_sent: typing.Callable[[], T_Result],
        connection_response_received: typing.Callable[[], T_Result],
        problem_report_pending: typing.Callable[[], T_Result],
        problem_report_sent: typing.Callable[[], T_Result],
        problem_report_received: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConnectionState.INVITATION_GENERATED:
            return invitation_generated()
        if self is ConnectionState.INVITATION_RECEIVED:
            return invitation_received()
        if self is ConnectionState.CONNECTION_REQUEST_PENDING:
            return connection_request_pending()
        if self is ConnectionState.CONNECTION_REQUEST_SENT:
            return connection_request_sent()
        if self is ConnectionState.CONNECTION_REQUEST_RECEIVED:
            return connection_request_received()
        if self is ConnectionState.CONNECTION_RESPONSE_PENDING:
            return connection_response_pending()
        if self is ConnectionState.CONNECTION_RESPONSE_SENT:
            return connection_response_sent()
        if self is ConnectionState.CONNECTION_RESPONSE_RECEIVED:
            return connection_response_received()
        if self is ConnectionState.PROBLEM_REPORT_PENDING:
            return problem_report_pending()
        if self is ConnectionState.PROBLEM_REPORT_SENT:
            return problem_report_sent()
        if self is ConnectionState.PROBLEM_REPORT_RECEIVED:
            return problem_report_received()
