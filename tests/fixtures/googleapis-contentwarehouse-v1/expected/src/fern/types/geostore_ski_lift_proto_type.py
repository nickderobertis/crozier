

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSkiLiftProtoType(enum.StrEnum):
    """
    clang-format on
    """

    TYPE_ANY = "TYPE_ANY"
    TYPE_SURFACE = "TYPE_SURFACE"
    TYPE_T_BAR = "TYPE_T_BAR"
    TYPE_J_BAR = "TYPE_J_BAR"
    TYPE_ROPE_TOW = "TYPE_ROPE_TOW"
    TYPE_POMA = "TYPE_POMA"
    TYPE_CARPET = "TYPE_CARPET"
    TYPE_FUNICULAR = "TYPE_FUNICULAR"
    TYPE_GONDOLA = "TYPE_GONDOLA"
    TYPE_CHAIR = "TYPE_CHAIR"
    TYPE_AERIAL = "TYPE_AERIAL"
    TYPE_TRAM = "TYPE_TRAM"

    def visit(
        self,
        type_any: typing.Callable[[], T_Result],
        type_surface: typing.Callable[[], T_Result],
        type_t_bar: typing.Callable[[], T_Result],
        type_j_bar: typing.Callable[[], T_Result],
        type_rope_tow: typing.Callable[[], T_Result],
        type_poma: typing.Callable[[], T_Result],
        type_carpet: typing.Callable[[], T_Result],
        type_funicular: typing.Callable[[], T_Result],
        type_gondola: typing.Callable[[], T_Result],
        type_chair: typing.Callable[[], T_Result],
        type_aerial: typing.Callable[[], T_Result],
        type_tram: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSkiLiftProtoType.TYPE_ANY:
            return type_any()
        if self is GeostoreSkiLiftProtoType.TYPE_SURFACE:
            return type_surface()
        if self is GeostoreSkiLiftProtoType.TYPE_T_BAR:
            return type_t_bar()
        if self is GeostoreSkiLiftProtoType.TYPE_J_BAR:
            return type_j_bar()
        if self is GeostoreSkiLiftProtoType.TYPE_ROPE_TOW:
            return type_rope_tow()
        if self is GeostoreSkiLiftProtoType.TYPE_POMA:
            return type_poma()
        if self is GeostoreSkiLiftProtoType.TYPE_CARPET:
            return type_carpet()
        if self is GeostoreSkiLiftProtoType.TYPE_FUNICULAR:
            return type_funicular()
        if self is GeostoreSkiLiftProtoType.TYPE_GONDOLA:
            return type_gondola()
        if self is GeostoreSkiLiftProtoType.TYPE_CHAIR:
            return type_chair()
        if self is GeostoreSkiLiftProtoType.TYPE_AERIAL:
            return type_aerial()
        if self is GeostoreSkiLiftProtoType.TYPE_TRAM:
            return type_tram()
