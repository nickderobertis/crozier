

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSchoolDistrictProtoType(enum.StrEnum):
    TYPE_UNIFIED = "TYPE_UNIFIED"
    TYPE_ELEMENTARY = "TYPE_ELEMENTARY"
    TYPE_SECONDARY = "TYPE_SECONDARY"

    def visit(
        self,
        type_unified: typing.Callable[[], T_Result],
        type_elementary: typing.Callable[[], T_Result],
        type_secondary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSchoolDistrictProtoType.TYPE_UNIFIED:
            return type_unified()
        if self is GeostoreSchoolDistrictProtoType.TYPE_ELEMENTARY:
            return type_elementary()
        if self is GeostoreSchoolDistrictProtoType.TYPE_SECONDARY:
            return type_secondary()
