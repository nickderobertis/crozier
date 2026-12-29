

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTimeComponentProtoComponentType(enum.StrEnum):
    COMPONENT_TYPE_POSITIVE = "COMPONENT_TYPE_POSITIVE"
    COMPONENT_TYPE_MISSING_DATA = "COMPONENT_TYPE_MISSING_DATA"

    def visit(
        self,
        component_type_positive: typing.Callable[[], T_Result],
        component_type_missing_data: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreTimeComponentProtoComponentType.COMPONENT_TYPE_POSITIVE:
            return component_type_positive()
        if self is GeostoreTimeComponentProtoComponentType.COMPONENT_TYPE_MISSING_DATA:
            return component_type_missing_data()
