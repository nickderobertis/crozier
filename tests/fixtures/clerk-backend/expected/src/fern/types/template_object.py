

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TemplateObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    TEMPLATE = "template"

    def visit(self, template: typing.Callable[[], T_Result]) -> T_Result:
        if self is TemplateObject.TEMPLATE:
            return template()
