

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SolarSystemObjectName(enum.StrEnum):
    """
    SolarSystemObjectName represents name of the solar system object.
    """

    SUN = "Sun"
    MOON = "Moon"
    MERCURY = "Mercury"
    VENUS = "Venus"
    MARS = "Mars"
    JUPITER = "Jupiter"
    SATURN = "Saturn"
    URANUS = "Uranus"
    NEPTUNE = "Neptune"

    def visit(
        self,
        sun: typing.Callable[[], T_Result],
        moon: typing.Callable[[], T_Result],
        mercury: typing.Callable[[], T_Result],
        venus: typing.Callable[[], T_Result],
        mars: typing.Callable[[], T_Result],
        jupiter: typing.Callable[[], T_Result],
        saturn: typing.Callable[[], T_Result],
        uranus: typing.Callable[[], T_Result],
        neptune: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SolarSystemObjectName.SUN:
            return sun()
        if self is SolarSystemObjectName.MOON:
            return moon()
        if self is SolarSystemObjectName.MERCURY:
            return mercury()
        if self is SolarSystemObjectName.VENUS:
            return venus()
        if self is SolarSystemObjectName.MARS:
            return mars()
        if self is SolarSystemObjectName.JUPITER:
            return jupiter()
        if self is SolarSystemObjectName.SATURN:
            return saturn()
        if self is SolarSystemObjectName.URANUS:
            return uranus()
        if self is SolarSystemObjectName.NEPTUNE:
            return neptune()
