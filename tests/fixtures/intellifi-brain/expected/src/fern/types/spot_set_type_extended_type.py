

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeExtendedType(enum.StrEnum):
    """
    Spot set type `extended`; Items that have the extended property (key) and match the requirement for value using the specified operator, as specified by this set
    """

    EXTENDED = "extended"

    def visit(self, extended: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeExtendedType.EXTENDED:
            return extended()
