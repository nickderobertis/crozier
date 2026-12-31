

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetType(enum.StrEnum):
    """
    Spot set type `any`; A wildcard that matches all type of items
    """

    ANY = "any"

    def visit(self, any: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetType.ANY:
            return any()
