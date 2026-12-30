

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeConditionType(enum.StrEnum):
    """
    Whether this Attribute is a custom dimension or custom attribute. If this is a custom dimension, it belongs to an Optimizely Classic experiment and is read-only.
    """

    CUSTOM_ATTRIBUTE = "custom_attribute"
    CUSTOM_DIMENSION = "custom_dimension"

    def visit(
        self, custom_attribute: typing.Callable[[], T_Result], custom_dimension: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AttributeConditionType.CUSTOM_ATTRIBUTE:
            return custom_attribute()
        if self is AttributeConditionType.CUSTOM_DIMENSION:
            return custom_dimension()
