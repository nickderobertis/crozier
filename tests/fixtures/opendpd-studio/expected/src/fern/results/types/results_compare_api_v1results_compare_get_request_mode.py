

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResultsCompareApiV1ResultsCompareGetRequestMode(enum.StrEnum):
    SAME_CONDITION = "same_condition"
    CROSS_CONDITION = "cross_condition"

    def visit(
        self, same_condition: typing.Callable[[], T_Result], cross_condition: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ResultsCompareApiV1ResultsCompareGetRequestMode.SAME_CONDITION:
            return same_condition()
        if self is ResultsCompareApiV1ResultsCompareGetRequestMode.CROSS_CONDITION:
            return cross_condition()
