

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JwtTemplateObject(enum.StrEnum):
    JWT_TEMPLATE = "jwt_template"

    def visit(self, jwt_template: typing.Callable[[], T_Result]) -> T_Result:
        if self is JwtTemplateObject.JWT_TEMPLATE:
            return jwt_template()
