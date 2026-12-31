

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UnprocessableEntityErrorBodyErrorCode(enum.StrEnum):
    """
    A short code indicating the error code returned.
    """

    UNPROCESSABLE_ENTITY = "unprocessable_entity"

    def visit(self, unprocessable_entity: typing.Callable[[], T_Result]) -> T_Result:
        if self is UnprocessableEntityErrorBodyErrorCode.UNPROCESSABLE_ENTITY:
            return unprocessable_entity()
