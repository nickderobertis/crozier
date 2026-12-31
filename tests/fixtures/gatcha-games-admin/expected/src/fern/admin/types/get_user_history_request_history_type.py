

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetUserHistoryRequestHistoryType(enum.StrEnum):
    BUNDLE = "bundle"
    INGAME = "ingame"

    def visit(self, bundle: typing.Callable[[], T_Result], ingame: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetUserHistoryRequestHistoryType.BUNDLE:
            return bundle()
        if self is GetUserHistoryRequestHistoryType.INGAME:
            return ingame()
