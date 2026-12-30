

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetResultProjectionRequestKind(enum.StrEnum):
    NUMERIC = "numeric"
    CATEGORICAL = "categorical"

    def visit(self, numeric: typing.Callable[[], T_Result], categorical: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetResultProjectionRequestKind.NUMERIC:
            return numeric()
        if self is GetResultProjectionRequestKind.CATEGORICAL:
            return categorical()
