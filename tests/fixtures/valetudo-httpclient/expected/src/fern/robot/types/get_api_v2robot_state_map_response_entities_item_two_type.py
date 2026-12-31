

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotStateMapResponseEntitiesItemTwoType(enum.StrEnum):
    PATH = "path"
    PREDICTED_PATH = "predicted_path"

    def visit(self, path: typing.Callable[[], T_Result], predicted_path: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV2RobotStateMapResponseEntitiesItemTwoType.PATH:
            return path()
        if self is GetApiV2RobotStateMapResponseEntitiesItemTwoType.PREDICTED_PATH:
            return predicted_path()
