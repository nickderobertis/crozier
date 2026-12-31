

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MissingrequiredparameterDescription(enum.StrEnum):
    A_REQUIRED_FIELD_PARAMETER_IS_MISSING = "A required field / parameter is missing."

    def visit(self, a_required_field_parameter_is_missing: typing.Callable[[], T_Result]) -> T_Result:
        if self is MissingrequiredparameterDescription.A_REQUIRED_FIELD_PARAMETER_IS_MISSING:
            return a_required_field_parameter_is_missing()
