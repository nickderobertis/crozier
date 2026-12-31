

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoRestrictedZoneType(enum.StrEnum):
    REGULAR = "regular"
    MOP = "mop"

    def visit(self, regular: typing.Callable[[], T_Result], mop: typing.Callable[[], T_Result]) -> T_Result:
        if self is ValetudoRestrictedZoneType.REGULAR:
            return regular()
        if self is ValetudoRestrictedZoneType.MOP:
            return mop()
