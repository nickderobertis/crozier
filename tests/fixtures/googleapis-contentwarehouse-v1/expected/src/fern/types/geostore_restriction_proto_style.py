

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRestrictionProtoStyle(enum.StrEnum):
    """
    Restriction Style defines the semantics of the subpath field, as defined above in the documentation of subpath.
    """

    STYLE_CONTIGUOUS = "STYLE_CONTIGUOUS"
    STYLE_SINGLE = "STYLE_SINGLE"
    STYLE_TURN = "STYLE_TURN"
    STYLE_IN_OUT = "STYLE_IN_OUT"

    def visit(
        self,
        style_contiguous: typing.Callable[[], T_Result],
        style_single: typing.Callable[[], T_Result],
        style_turn: typing.Callable[[], T_Result],
        style_in_out: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRestrictionProtoStyle.STYLE_CONTIGUOUS:
            return style_contiguous()
        if self is GeostoreRestrictionProtoStyle.STYLE_SINGLE:
            return style_single()
        if self is GeostoreRestrictionProtoStyle.STYLE_TURN:
            return style_turn()
        if self is GeostoreRestrictionProtoStyle.STYLE_IN_OUT:
            return style_in_out()
