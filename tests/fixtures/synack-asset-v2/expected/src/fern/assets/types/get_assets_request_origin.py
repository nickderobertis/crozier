

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAssetsRequestOrigin(enum.StrEnum):
    PROVIDED = "provided"
    DISCOVERED = "discovered"

    def visit(self, provided: typing.Callable[[], T_Result], discovered: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAssetsRequestOrigin.PROVIDED:
            return provided()
        if self is GetAssetsRequestOrigin.DISCOVERED:
            return discovered()
