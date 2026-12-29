

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusSep24(enum.StrEnum):
    """
    Possible status value for SEP-24 transactions
    """

    INCOMPLETE = "incomplete"
    COMPLETED = "completed"
    REFUNDED = "refunded"
    EXPIRED = "expired"
    ERROR = "error"
    PENDING_STELLAR = "pending_stellar"
    PENDING_EXTERNAL = "pending_external"
    PENDING_USER_TRANSFER_START = "pending_user_transfer_start"
    PENDING_USER_TRANSFER_COMPLETE = "pending_user_transfer_complete"
    PENDING_ANCHOR = "pending_anchor"
    PENDING_TRUST = "pending_trust"
    PENDING_USER = "pending_user"
    NO_MARKET = "no_market"
    TOO_SMALL = "too_small"
    TOO_LARGE = "too_large"

    def visit(
        self,
        incomplete: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        refunded: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        pending_stellar: typing.Callable[[], T_Result],
        pending_external: typing.Callable[[], T_Result],
        pending_user_transfer_start: typing.Callable[[], T_Result],
        pending_user_transfer_complete: typing.Callable[[], T_Result],
        pending_anchor: typing.Callable[[], T_Result],
        pending_trust: typing.Callable[[], T_Result],
        pending_user: typing.Callable[[], T_Result],
        no_market: typing.Callable[[], T_Result],
        too_small: typing.Callable[[], T_Result],
        too_large: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusSep24.INCOMPLETE:
            return incomplete()
        if self is StatusSep24.COMPLETED:
            return completed()
        if self is StatusSep24.REFUNDED:
            return refunded()
        if self is StatusSep24.EXPIRED:
            return expired()
        if self is StatusSep24.ERROR:
            return error()
        if self is StatusSep24.PENDING_STELLAR:
            return pending_stellar()
        if self is StatusSep24.PENDING_EXTERNAL:
            return pending_external()
        if self is StatusSep24.PENDING_USER_TRANSFER_START:
            return pending_user_transfer_start()
        if self is StatusSep24.PENDING_USER_TRANSFER_COMPLETE:
            return pending_user_transfer_complete()
        if self is StatusSep24.PENDING_ANCHOR:
            return pending_anchor()
        if self is StatusSep24.PENDING_TRUST:
            return pending_trust()
        if self is StatusSep24.PENDING_USER:
            return pending_user()
        if self is StatusSep24.NO_MARKET:
            return no_market()
        if self is StatusSep24.TOO_SMALL:
            return too_small()
        if self is StatusSep24.TOO_LARGE:
            return too_large()
