

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefCompactKgPropertyValueValueStatus(enum.StrEnum):
    HAS_UNKNOWN_VALUE = "HAS_UNKNOWN_VALUE"
    HAS_NO_VALUE = "HAS_NO_VALUE"

    def visit(
        self, has_unknown_value: typing.Callable[[], T_Result], has_no_value: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RepositoryWebrefCompactKgPropertyValueValueStatus.HAS_UNKNOWN_VALUE:
            return has_unknown_value()
        if self is RepositoryWebrefCompactKgPropertyValueValueStatus.HAS_NO_VALUE:
            return has_no_value()
