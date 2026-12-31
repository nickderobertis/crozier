

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintRestoreJobSyncEngine(enum.StrEnum):
    V3 = "v3"

    def visit(self, v3: typing.Callable[[], T_Result]) -> T_Result:
        if self is BlueprintRestoreJobSyncEngine.V3:
            return v3()
