

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DfspConnectivityStatusItemPingStatus(enum.StrEnum):
    """
    Current ping status of the DFSP
    """

    SUCCESS = "SUCCESS"
    NOT_REACHABLE = "NOT_REACHABLE"
    JWS_FAILED = "JWS_FAILED"
    TIMED_OUT = "TIMED_OUT"
    PING_ERROR = "PING_ERROR"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        not_reachable: typing.Callable[[], T_Result],
        jws_failed: typing.Callable[[], T_Result],
        timed_out: typing.Callable[[], T_Result],
        ping_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DfspConnectivityStatusItemPingStatus.SUCCESS:
            return success()
        if self is DfspConnectivityStatusItemPingStatus.NOT_REACHABLE:
            return not_reachable()
        if self is DfspConnectivityStatusItemPingStatus.JWS_FAILED:
            return jws_failed()
        if self is DfspConnectivityStatusItemPingStatus.TIMED_OUT:
            return timed_out()
        if self is DfspConnectivityStatusItemPingStatus.PING_ERROR:
            return ping_error()
