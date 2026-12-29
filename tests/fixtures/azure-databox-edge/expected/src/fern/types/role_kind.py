

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RoleKind(enum.StrEnum):
    """
    Role type.
    """

    IOT = "IOT"
    ASA = "ASA"
    FUNCTIONS = "Functions"
    COGNITIVE = "Cognitive"

    def visit(
        self,
        iot: typing.Callable[[], T_Result],
        asa: typing.Callable[[], T_Result],
        functions: typing.Callable[[], T_Result],
        cognitive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RoleKind.IOT:
            return iot()
        if self is RoleKind.ASA:
            return asa()
        if self is RoleKind.FUNCTIONS:
            return functions()
        if self is RoleKind.COGNITIVE:
            return cognitive()
