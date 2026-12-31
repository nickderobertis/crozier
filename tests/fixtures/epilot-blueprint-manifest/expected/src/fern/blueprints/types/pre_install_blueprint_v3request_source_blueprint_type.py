

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PreInstallBlueprintV3RequestSourceBlueprintType(enum.StrEnum):
    MARKETPLACE = "marketplace"

    def visit(self, marketplace: typing.Callable[[], T_Result]) -> T_Result:
        if self is PreInstallBlueprintV3RequestSourceBlueprintType.MARKETPLACE:
            return marketplace()
