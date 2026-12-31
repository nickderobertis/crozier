

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoMapSnapshotMapEntitiesItemTwoType(enum.StrEnum):
    PATH = "path"
    PREDICTED_PATH = "predicted_path"

    def visit(self, path: typing.Callable[[], T_Result], predicted_path: typing.Callable[[], T_Result]) -> T_Result:
        if self is ValetudoMapSnapshotMapEntitiesItemTwoType.PATH:
            return path()
        if self is ValetudoMapSnapshotMapEntitiesItemTwoType.PREDICTED_PATH:
            return predicted_path()
