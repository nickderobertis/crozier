

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FreebasePropertyValueValueStatus(enum.StrEnum):
    """
    If ValueStatus is not set at all, the implication is that there are well-known value(s), specified in the "value" field. (It should be considered malformed data to have value_status set when len(values) > 0.)
    """

    HAS_UNKNOWN_VALUE = "HAS_UNKNOWN_VALUE"
    HAS_NO_VALUE = "HAS_NO_VALUE"

    def visit(
        self, has_unknown_value: typing.Callable[[], T_Result], has_no_value: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is FreebasePropertyValueValueStatus.HAS_UNKNOWN_VALUE:
            return has_unknown_value()
        if self is FreebasePropertyValueValueStatus.HAS_NO_VALUE:
            return has_no_value()
