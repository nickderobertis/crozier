

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServerInfoState(enum.StrEnum):
    """
    Server state
    """

    LIVE = "live"
    DRAINING = "draining"
    PRE_INITIALIZING = "pre_initializing"
    INITIALIZING = "initializing"

    def visit(
        self,
        live: typing.Callable[[], T_Result],
        draining: typing.Callable[[], T_Result],
        pre_initializing: typing.Callable[[], T_Result],
        initializing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ServerInfoState.LIVE:
            return live()
        if self is ServerInfoState.DRAINING:
            return draining()
        if self is ServerInfoState.PRE_INITIALIZING:
            return pre_initializing()
        if self is ServerInfoState.INITIALIZING:
            return initializing()
