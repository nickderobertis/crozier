

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteLegRequestReason(enum.StrEnum):
    """
    Disconnect reason. Only honored for unanswered SIP inbound legs (state `ringing` or `early_media`); on connected legs the body is ignored and the leg is hung up with the legacy `api_hangup` reason. The value flows through to `leg.disconnected`'s `cdr.reason` and selects the SIP final response: `busy`→486, `declined`/`rejected`→603, `unavailable`→480, `not_found`→404, `forbidden`→403, `server_error`→500.
    """

    BUSY = "busy"
    DECLINED = "declined"
    REJECTED = "rejected"
    UNAVAILABLE = "unavailable"
    NOT_FOUND = "not_found"
    FORBIDDEN = "forbidden"
    SERVER_ERROR = "server_error"

    def visit(
        self,
        busy: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
        server_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeleteLegRequestReason.BUSY:
            return busy()
        if self is DeleteLegRequestReason.DECLINED:
            return declined()
        if self is DeleteLegRequestReason.REJECTED:
            return rejected()
        if self is DeleteLegRequestReason.UNAVAILABLE:
            return unavailable()
        if self is DeleteLegRequestReason.NOT_FOUND:
            return not_found()
        if self is DeleteLegRequestReason.FORBIDDEN:
            return forbidden()
        if self is DeleteLegRequestReason.SERVER_ERROR:
            return server_error()
