

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeBalanceType(enum.StrEnum):
    """
    The type of balance for the account.
    Encoded with allowable values of:
    * 'ClosingAvailable' - end of day balance specifying the amount available to User 1 to withdraw or use.
    * 'ClosingBooked' - end of day balance including value of payments for cheques or payments which have not been cleared yet.
    * 'ClosingCleared' - end of day balance including value of payments for cheques or payments which have been cleared.
    * 'Expected' - intra day balance including value of payments for cheques or payments which have been cleared.
    * 'ForwardAvailable' - intraday balance specifying the amount available to User 1 to withdraw or use considering forward dated payments or other intraday payments or cheques that will be clearing to the account.
    * 'Information' - TBC.
    * 'InterimAvailable' - intraday balance specifying the amount available to User 1 to withdraw or use (most probably real-time.'InterimBooked' - intraday balance including value of payments for cheques or payments which have not been cleared yet.
    * 'InterimCleared' - intraday balance including value of payments for cheques or payments which have been cleared (probably real-time).
    * 'OpeningAvailable' - start of day balance specifying the amount available to User 1 to withdraw or use.
    * 'OpeningBooked' - start of day balance including value of payments for cheques or payments which have not been cleared yet.
    * 'OpeningCleared' - start of day balance including value of payments for cheques or payments which have been cleared.
    * 'PreviouslyClosedBooked' -TBC.

    Note: LFIs support different types for presenting account balance, so this list is used to support different LFI systems in UAE.
    """

    CLOSING_AVAILABLE = "ClosingAvailable"
    CLOSING_BOOKED = "ClosingBooked"
    CLOSING_CLEARED = "ClosingCleared"
    EXPECTED = "Expected"
    FORWARD_AVAILABLE = "ForwardAvailable"
    INFORMATION = "Information"
    INTERIM_AVAILABLE = "InterimAvailable"
    INTERIM_BOOKED = "InterimBooked"
    INTERIM_CLEARED = "InterimCleared"
    OPENING_AVAILABLE = "OpeningAvailable"
    OPENING_BOOKED = "OpeningBooked"
    OPENING_CLEARED = "OpeningCleared"
    PREVIOUSLY_CLOSED_BOOKED = "PreviouslyClosedBooked"

    def visit(
        self,
        closing_available: typing.Callable[[], T_Result],
        closing_booked: typing.Callable[[], T_Result],
        closing_cleared: typing.Callable[[], T_Result],
        expected: typing.Callable[[], T_Result],
        forward_available: typing.Callable[[], T_Result],
        information: typing.Callable[[], T_Result],
        interim_available: typing.Callable[[], T_Result],
        interim_booked: typing.Callable[[], T_Result],
        interim_cleared: typing.Callable[[], T_Result],
        opening_available: typing.Callable[[], T_Result],
        opening_booked: typing.Callable[[], T_Result],
        opening_cleared: typing.Callable[[], T_Result],
        previously_closed_booked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeBalanceType.CLOSING_AVAILABLE:
            return closing_available()
        if self is CbuaeBalanceType.CLOSING_BOOKED:
            return closing_booked()
        if self is CbuaeBalanceType.CLOSING_CLEARED:
            return closing_cleared()
        if self is CbuaeBalanceType.EXPECTED:
            return expected()
        if self is CbuaeBalanceType.FORWARD_AVAILABLE:
            return forward_available()
        if self is CbuaeBalanceType.INFORMATION:
            return information()
        if self is CbuaeBalanceType.INTERIM_AVAILABLE:
            return interim_available()
        if self is CbuaeBalanceType.INTERIM_BOOKED:
            return interim_booked()
        if self is CbuaeBalanceType.INTERIM_CLEARED:
            return interim_cleared()
        if self is CbuaeBalanceType.OPENING_AVAILABLE:
            return opening_available()
        if self is CbuaeBalanceType.OPENING_BOOKED:
            return opening_booked()
        if self is CbuaeBalanceType.OPENING_CLEARED:
            return opening_cleared()
        if self is CbuaeBalanceType.PREVIOUSLY_CLOSED_BOOKED:
            return previously_closed_booked()
