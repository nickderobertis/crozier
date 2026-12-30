

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftMeasureType(enum.StrEnum):
    NUMBER = "NUMBER"
    PERCENT = "PERCENT"
    ORDINAL = "ORDINAL"
    DATE = "DATE"
    TIME = "TIME"
    PERIOD = "PERIOD"
    CURRENCY = "CURRENCY"
    LENGTH = "LENGTH"
    AREA = "AREA"
    VOLUME = "VOLUME"
    MASS = "MASS"
    TEMPERATURE = "TEMPERATURE"
    ANGLE = "ANGLE"
    BRIGHTNESS = "BRIGHTNESS"
    CHARGE = "CHARGE"
    DATA = "DATA"
    DATA_RATE = "DATA_RATE"
    DURATION = "DURATION"
    ENERGY = "ENERGY"
    FREQUENCY = "FREQUENCY"
    FUEL_EFFICIENCY = "FUEL_EFFICIENCY"
    POWER = "POWER"
    PRESSURE = "PRESSURE"
    SPEED = "SPEED"
    VOLTAGE = "VOLTAGE"
    RESISTANCE = "RESISTANCE"
    FORCE = "FORCE"

    def visit(
        self,
        number: typing.Callable[[], T_Result],
        percent: typing.Callable[[], T_Result],
        ordinal: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        time: typing.Callable[[], T_Result],
        period: typing.Callable[[], T_Result],
        currency: typing.Callable[[], T_Result],
        length: typing.Callable[[], T_Result],
        area: typing.Callable[[], T_Result],
        volume: typing.Callable[[], T_Result],
        mass: typing.Callable[[], T_Result],
        temperature: typing.Callable[[], T_Result],
        angle: typing.Callable[[], T_Result],
        brightness: typing.Callable[[], T_Result],
        charge: typing.Callable[[], T_Result],
        data: typing.Callable[[], T_Result],
        data_rate: typing.Callable[[], T_Result],
        duration: typing.Callable[[], T_Result],
        energy: typing.Callable[[], T_Result],
        frequency: typing.Callable[[], T_Result],
        fuel_efficiency: typing.Callable[[], T_Result],
        power: typing.Callable[[], T_Result],
        pressure: typing.Callable[[], T_Result],
        speed: typing.Callable[[], T_Result],
        voltage: typing.Callable[[], T_Result],
        resistance: typing.Callable[[], T_Result],
        force: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftMeasureType.NUMBER:
            return number()
        if self is NlpSaftMeasureType.PERCENT:
            return percent()
        if self is NlpSaftMeasureType.ORDINAL:
            return ordinal()
        if self is NlpSaftMeasureType.DATE:
            return date()
        if self is NlpSaftMeasureType.TIME:
            return time()
        if self is NlpSaftMeasureType.PERIOD:
            return period()
        if self is NlpSaftMeasureType.CURRENCY:
            return currency()
        if self is NlpSaftMeasureType.LENGTH:
            return length()
        if self is NlpSaftMeasureType.AREA:
            return area()
        if self is NlpSaftMeasureType.VOLUME:
            return volume()
        if self is NlpSaftMeasureType.MASS:
            return mass()
        if self is NlpSaftMeasureType.TEMPERATURE:
            return temperature()
        if self is NlpSaftMeasureType.ANGLE:
            return angle()
        if self is NlpSaftMeasureType.BRIGHTNESS:
            return brightness()
        if self is NlpSaftMeasureType.CHARGE:
            return charge()
        if self is NlpSaftMeasureType.DATA:
            return data()
        if self is NlpSaftMeasureType.DATA_RATE:
            return data_rate()
        if self is NlpSaftMeasureType.DURATION:
            return duration()
        if self is NlpSaftMeasureType.ENERGY:
            return energy()
        if self is NlpSaftMeasureType.FREQUENCY:
            return frequency()
        if self is NlpSaftMeasureType.FUEL_EFFICIENCY:
            return fuel_efficiency()
        if self is NlpSaftMeasureType.POWER:
            return power()
        if self is NlpSaftMeasureType.PRESSURE:
            return pressure()
        if self is NlpSaftMeasureType.SPEED:
            return speed()
        if self is NlpSaftMeasureType.VOLTAGE:
            return voltage()
        if self is NlpSaftMeasureType.RESISTANCE:
            return resistance()
        if self is NlpSaftMeasureType.FORCE:
            return force()
