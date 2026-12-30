

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodsMeasurement(enum.StrEnum):
    """
    Goods measurement.
    """

    PIECE = "PIECE"
    CENTIMETRE = "CENTIMETRE"
    METRE = "METRE"
    MILLILITRE = "MILLILITRE"
    LITRE = "LITRE"
    GRAM = "GRAM"
    KILOGRAM = "KILOGRAM"
    TON = "TON"
    SQUARE_METRE = "SQUARE_METRE"
    CUBIC_METRE = "CUBIC_METRE"
    DAY = "DAY"
    HOUR = "HOUR"
    MINUTE = "MINUTE"
    KILOMETRE = "KILOMETRE"

    def visit(
        self,
        piece: typing.Callable[[], T_Result],
        centimetre: typing.Callable[[], T_Result],
        metre: typing.Callable[[], T_Result],
        millilitre: typing.Callable[[], T_Result],
        litre: typing.Callable[[], T_Result],
        gram: typing.Callable[[], T_Result],
        kilogram: typing.Callable[[], T_Result],
        ton: typing.Callable[[], T_Result],
        square_metre: typing.Callable[[], T_Result],
        cubic_metre: typing.Callable[[], T_Result],
        day: typing.Callable[[], T_Result],
        hour: typing.Callable[[], T_Result],
        minute: typing.Callable[[], T_Result],
        kilometre: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodsMeasurement.PIECE:
            return piece()
        if self is GoodsMeasurement.CENTIMETRE:
            return centimetre()
        if self is GoodsMeasurement.METRE:
            return metre()
        if self is GoodsMeasurement.MILLILITRE:
            return millilitre()
        if self is GoodsMeasurement.LITRE:
            return litre()
        if self is GoodsMeasurement.GRAM:
            return gram()
        if self is GoodsMeasurement.KILOGRAM:
            return kilogram()
        if self is GoodsMeasurement.TON:
            return ton()
        if self is GoodsMeasurement.SQUARE_METRE:
            return square_metre()
        if self is GoodsMeasurement.CUBIC_METRE:
            return cubic_metre()
        if self is GoodsMeasurement.DAY:
            return day()
        if self is GoodsMeasurement.HOUR:
            return hour()
        if self is GoodsMeasurement.MINUTE:
            return minute()
        if self is GoodsMeasurement.KILOMETRE:
            return kilometre()
