

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSkiBoundaryProtoType(enum.StrEnum):
    TYPE_ANY = "TYPE_ANY"
    TYPE_DANGER = "TYPE_DANGER"
    TYPE_SKI_AREA = "TYPE_SKI_AREA"
    TYPE_SLOW_ZONE = "TYPE_SLOW_ZONE"

    def visit(
        self,
        type_any: typing.Callable[[], T_Result],
        type_danger: typing.Callable[[], T_Result],
        type_ski_area: typing.Callable[[], T_Result],
        type_slow_zone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSkiBoundaryProtoType.TYPE_ANY:
            return type_any()
        if self is GeostoreSkiBoundaryProtoType.TYPE_DANGER:
            return type_danger()
        if self is GeostoreSkiBoundaryProtoType.TYPE_SKI_AREA:
            return type_ski_area()
        if self is GeostoreSkiBoundaryProtoType.TYPE_SLOW_ZONE:
            return type_slow_zone()
