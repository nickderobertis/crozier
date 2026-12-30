

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeclarationAttributesState(enum.StrEnum):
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
        if self is DeclarationAttributesState.SUBMITTED:
            return submitted()
        if self is DeclarationAttributesState.ELIGIBLE:
            return eligible()
        if self is DeclarationAttributesState.PAYABLE:
            return payable()
        if self is DeclarationAttributesState.PAID:
            return paid()
        if self is DeclarationAttributesState.VOIDED:
            return voided()
        if self is DeclarationAttributesState.AWAITING_CLAWBACK:
            return awaiting_clawback()
        if self is DeclarationAttributesState.CLAWED_BACK:
            return clawed_back()
