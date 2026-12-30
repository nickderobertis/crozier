

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MountPointMapRoleType(enum.StrEnum):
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
        if self is MountPointMapRoleType.IOT:
            return iot()
        if self is MountPointMapRoleType.ASA:
            return asa()
        if self is MountPointMapRoleType.FUNCTIONS:
            return functions()
        if self is MountPointMapRoleType.COGNITIVE:
            return cognitive()
