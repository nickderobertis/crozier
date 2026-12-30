

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationCreateAttributesState(enum.StrEnum):
    """
    Indicates the state of this payment declaration.
    """

    SUBMITTED = "submitted"
    ELIGIBLE = "eligible"
    PAYABLE = "payable"
    PAID = "paid"
    VOIDED = "voided"
    AWAITING_CLAWBACK = "awaiting-clawback"
    CLAWED_BACK = "clawed-back"

    def visit(
        self,
        submitted: typing.Callable[[], T_Result],
        eligible: typing.Callable[[], T_Result],
        payable: typing.Callable[[], T_Result],
        paid: typing.Callable[[], T_Result],
        voided: typing.Callable[[], T_Result],
        awaiting_clawback: typing.Callable[[], T_Result],
        clawed_back: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeclarationCreateAttributesState.SUBMITTED:
            return submitted()
        if self is DeclarationCreateAttributesState.ELIGIBLE:
            return eligible()
        if self is DeclarationCreateAttributesState.PAYABLE:
            return payable()
        if self is DeclarationCreateAttributesState.PAID:
            return paid()
        if self is DeclarationCreateAttributesState.VOIDED:
            return voided()
        if self is DeclarationCreateAttributesState.AWAITING_CLAWBACK:
            return awaiting_clawback()
        if self is DeclarationCreateAttributesState.CLAWED_BACK:
            return clawed_back()
