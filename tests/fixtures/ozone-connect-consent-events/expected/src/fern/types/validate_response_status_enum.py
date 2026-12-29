

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValidateResponseStatusEnum(enum.StrEnum):
    VALID = "valid"
    INVALID = "invalid"

    def visit(self, valid: typing.Callable[[], T_Result], invalid: typing.Callable[[], T_Result]) -> T_Result:
        if self is ValidateResponseStatusEnum.VALID:
            return valid()
        if self is ValidateResponseStatusEnum.INVALID:
            return invalid()
