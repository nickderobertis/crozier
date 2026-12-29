

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutDerivativesApiV3SelfTradeStrategyResponseStrategy(enum.StrEnum):
    REJECT_MAKER = "REJECT_MAKER"
    CANCEL_MAKER_SELF = "CANCEL_MAKER_SELF"
    CANCEL_MAKER_CHILD = "CANCEL_MAKER_CHILD"
    CANCEL_MAKER_ANY = "CANCEL_MAKER_ANY"

    def visit(
        self,
        reject_maker: typing.Callable[[], T_Result],
        cancel_maker_self: typing.Callable[[], T_Result],
        cancel_maker_child: typing.Callable[[], T_Result],
        cancel_maker_any: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutDerivativesApiV3SelfTradeStrategyResponseStrategy.REJECT_MAKER:
            return reject_maker()
        if self is PutDerivativesApiV3SelfTradeStrategyResponseStrategy.CANCEL_MAKER_SELF:
            return cancel_maker_self()
        if self is PutDerivativesApiV3SelfTradeStrategyResponseStrategy.CANCEL_MAKER_CHILD:
            return cancel_maker_child()
        if self is PutDerivativesApiV3SelfTradeStrategyResponseStrategy.CANCEL_MAKER_ANY:
            return cancel_maker_any()
