

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttentionalEntitiesSpatialPropertiesVisibility(enum.StrEnum):
    UNKNOWN_VISIBILITY = "UNKNOWN_VISIBILITY"
    VISIBLE = "VISIBLE"
    HIDDEN = "HIDDEN"

    def visit(
        self,
        unknown_visibility: typing.Callable[[], T_Result],
        visible: typing.Callable[[], T_Result],
        hidden: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttentionalEntitiesSpatialPropertiesVisibility.UNKNOWN_VISIBILITY:
            return unknown_visibility()
        if self is AttentionalEntitiesSpatialPropertiesVisibility.VISIBLE:
            return visible()
        if self is AttentionalEntitiesSpatialPropertiesVisibility.HIDDEN:
            return hidden()
