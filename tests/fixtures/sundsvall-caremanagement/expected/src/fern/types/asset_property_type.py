

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetPropertyType(enum.StrEnum):
    """
    Type of real estate property
    """

    CONDOMINIUM = "CONDOMINIUM"
    HOUSE = "HOUSE"
    PROPERTY = "PROPERTY"
    HOLIDAY_HOME = "HOLIDAY_HOME"

    def visit(
        self,
        condominium: typing.Callable[[], T_Result],
        house: typing.Callable[[], T_Result],
        property: typing.Callable[[], T_Result],
        holiday_home: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetPropertyType.CONDOMINIUM:
            return condominium()
        if self is AssetPropertyType.HOUSE:
            return house()
        if self is AssetPropertyType.PROPERTY:
            return property()
        if self is AssetPropertyType.HOLIDAY_HOME:
            return holiday_home()
