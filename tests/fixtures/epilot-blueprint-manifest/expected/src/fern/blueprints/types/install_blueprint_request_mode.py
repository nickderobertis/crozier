

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class InstallBlueprintRequestMode(enum.StrEnum):
    """
    Installation mode
    """

    SIMPLE = "simple"
    ADVANCED = "advanced"

    def visit(self, simple: typing.Callable[[], T_Result], advanced: typing.Callable[[], T_Result]) -> T_Result:
        if self is InstallBlueprintRequestMode.SIMPLE:
            return simple()
        if self is InstallBlueprintRequestMode.ADVANCED:
            return advanced()
