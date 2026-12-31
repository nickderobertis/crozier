

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OperationType(enum.StrEnum):
    """
    Operator-initiated on-chain operation recorded in the audit trail
    """

    BOND_CREATE = "BOND_CREATE"
    BOND_DISABLE = "BOND_DISABLE"
    AUCTION_CREATE = "AUCTION_CREATE"
    AUCTION_CLOSE = "AUCTION_CLOSE"
    AUCTION_CANCEL = "AUCTION_CANCEL"
    AUCTION_FINALISE = "AUCTION_FINALISE"
    COUPON_PAYMENT = "COUPON_PAYMENT"
    REDEMPTION = "REDEMPTION"
    BID_SUBMISSION = "BID_SUBMISSION"
    WNOK_MINT = "WNOK_MINT"
    WNOK_BURN = "WNOK_BURN"
    WNOK_TRANSFER = "WNOK_TRANSFER"
    WNOK_ALLOWLIST_ADD = "WNOK_ALLOWLIST_ADD"
    WNOK_ALLOWLIST_REMOVE = "WNOK_ALLOWLIST_REMOVE"
    BANK_CREATE = "BANK_CREATE"
    TBD_MINT = "TBD_MINT"
    TBD_BURN = "TBD_BURN"
    TBD_TRANSFER = "TBD_TRANSFER"
    TBD_ALLOWLIST_ADD = "TBD_ALLOWLIST_ADD"
    TBD_ALLOWLIST_REMOVE = "TBD_ALLOWLIST_REMOVE"

    def visit(
        self,
        bond_create: typing.Callable[[], T_Result],
        bond_disable: typing.Callable[[], T_Result],
        auction_create: typing.Callable[[], T_Result],
        auction_close: typing.Callable[[], T_Result],
        auction_cancel: typing.Callable[[], T_Result],
        auction_finalise: typing.Callable[[], T_Result],
        coupon_payment: typing.Callable[[], T_Result],
        redemption: typing.Callable[[], T_Result],
        bid_submission: typing.Callable[[], T_Result],
        wnok_mint: typing.Callable[[], T_Result],
        wnok_burn: typing.Callable[[], T_Result],
        wnok_transfer: typing.Callable[[], T_Result],
        wnok_allowlist_add: typing.Callable[[], T_Result],
        wnok_allowlist_remove: typing.Callable[[], T_Result],
        bank_create: typing.Callable[[], T_Result],
        tbd_mint: typing.Callable[[], T_Result],
        tbd_burn: typing.Callable[[], T_Result],
        tbd_transfer: typing.Callable[[], T_Result],
        tbd_allowlist_add: typing.Callable[[], T_Result],
        tbd_allowlist_remove: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OperationType.BOND_CREATE:
            return bond_create()
        if self is OperationType.BOND_DISABLE:
            return bond_disable()
        if self is OperationType.AUCTION_CREATE:
            return auction_create()
        if self is OperationType.AUCTION_CLOSE:
            return auction_close()
        if self is OperationType.AUCTION_CANCEL:
            return auction_cancel()
        if self is OperationType.AUCTION_FINALISE:
            return auction_finalise()
        if self is OperationType.COUPON_PAYMENT:
            return coupon_payment()
        if self is OperationType.REDEMPTION:
            return redemption()
        if self is OperationType.BID_SUBMISSION:
            return bid_submission()
        if self is OperationType.WNOK_MINT:
            return wnok_mint()
        if self is OperationType.WNOK_BURN:
            return wnok_burn()
        if self is OperationType.WNOK_TRANSFER:
            return wnok_transfer()
        if self is OperationType.WNOK_ALLOWLIST_ADD:
            return wnok_allowlist_add()
        if self is OperationType.WNOK_ALLOWLIST_REMOVE:
            return wnok_allowlist_remove()
        if self is OperationType.BANK_CREATE:
            return bank_create()
        if self is OperationType.TBD_MINT:
            return tbd_mint()
        if self is OperationType.TBD_BURN:
            return tbd_burn()
        if self is OperationType.TBD_TRANSFER:
            return tbd_transfer()
        if self is OperationType.TBD_ALLOWLIST_ADD:
            return tbd_allowlist_add()
        if self is OperationType.TBD_ALLOWLIST_REMOVE:
            return tbd_allowlist_remove()
