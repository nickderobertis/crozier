

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePriceRangeProtoUnits(enum.StrEnum):
    """
    clang-format on
    """

    ANY_UNITS = "ANY_UNITS"
    PER_USE = "PER_USE"
    PER_PHONE_CALL = "PER_PHONE_CALL"
    PER_RIDE = "PER_RIDE"
    PER_TIME_UNIT = "PER_TIME_UNIT"
    PER_SECOND = "PER_SECOND"
    PER_MINUTE = "PER_MINUTE"
    PER_HOUR = "PER_HOUR"
    PER_DAY = "PER_DAY"
    PER_NIGHT = "PER_NIGHT"
    PER_WEEK = "PER_WEEK"
    PER_MONTH = "PER_MONTH"
    PER_YEAR = "PER_YEAR"
    PER_VOLUME_UNIT = "PER_VOLUME_UNIT"
    PER_LITER = "PER_LITER"
    PER_GLASS = "PER_GLASS"
    PER_BOTTLE = "PER_BOTTLE"
    PER_POT = "PER_POT"
    PER_LENGTH_UNIT = "PER_LENGTH_UNIT"
    PER_CENTIMETER = "PER_CENTIMETER"
    PER_METER = "PER_METER"
    PER_KILOMETER = "PER_KILOMETER"
    PER_MASS_UNIT = "PER_MASS_UNIT"
    PER_GRAM = "PER_GRAM"
    PER_KILOGRAM = "PER_KILOGRAM"
    PER_OUNCE = "PER_OUNCE"
    PER_POUND = "PER_POUND"

    def visit(
        self,
        any_units: typing.Callable[[], T_Result],
        per_use: typing.Callable[[], T_Result],
        per_phone_call: typing.Callable[[], T_Result],
        per_ride: typing.Callable[[], T_Result],
        per_time_unit: typing.Callable[[], T_Result],
        per_second: typing.Callable[[], T_Result],
        per_minute: typing.Callable[[], T_Result],
        per_hour: typing.Callable[[], T_Result],
        per_day: typing.Callable[[], T_Result],
        per_night: typing.Callable[[], T_Result],
        per_week: typing.Callable[[], T_Result],
        per_month: typing.Callable[[], T_Result],
        per_year: typing.Callable[[], T_Result],
        per_volume_unit: typing.Callable[[], T_Result],
        per_liter: typing.Callable[[], T_Result],
        per_glass: typing.Callable[[], T_Result],
        per_bottle: typing.Callable[[], T_Result],
        per_pot: typing.Callable[[], T_Result],
        per_length_unit: typing.Callable[[], T_Result],
        per_centimeter: typing.Callable[[], T_Result],
        per_meter: typing.Callable[[], T_Result],
        per_kilometer: typing.Callable[[], T_Result],
        per_mass_unit: typing.Callable[[], T_Result],
        per_gram: typing.Callable[[], T_Result],
        per_kilogram: typing.Callable[[], T_Result],
        per_ounce: typing.Callable[[], T_Result],
        per_pound: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePriceRangeProtoUnits.ANY_UNITS:
            return any_units()
        if self is GeostorePriceRangeProtoUnits.PER_USE:
            return per_use()
        if self is GeostorePriceRangeProtoUnits.PER_PHONE_CALL:
            return per_phone_call()
        if self is GeostorePriceRangeProtoUnits.PER_RIDE:
            return per_ride()
        if self is GeostorePriceRangeProtoUnits.PER_TIME_UNIT:
            return per_time_unit()
        if self is GeostorePriceRangeProtoUnits.PER_SECOND:
            return per_second()
        if self is GeostorePriceRangeProtoUnits.PER_MINUTE:
            return per_minute()
        if self is GeostorePriceRangeProtoUnits.PER_HOUR:
            return per_hour()
        if self is GeostorePriceRangeProtoUnits.PER_DAY:
            return per_day()
        if self is GeostorePriceRangeProtoUnits.PER_NIGHT:
            return per_night()
        if self is GeostorePriceRangeProtoUnits.PER_WEEK:
            return per_week()
        if self is GeostorePriceRangeProtoUnits.PER_MONTH:
            return per_month()
        if self is GeostorePriceRangeProtoUnits.PER_YEAR:
            return per_year()
        if self is GeostorePriceRangeProtoUnits.PER_VOLUME_UNIT:
            return per_volume_unit()
        if self is GeostorePriceRangeProtoUnits.PER_LITER:
            return per_liter()
        if self is GeostorePriceRangeProtoUnits.PER_GLASS:
            return per_glass()
        if self is GeostorePriceRangeProtoUnits.PER_BOTTLE:
            return per_bottle()
        if self is GeostorePriceRangeProtoUnits.PER_POT:
            return per_pot()
        if self is GeostorePriceRangeProtoUnits.PER_LENGTH_UNIT:
            return per_length_unit()
        if self is GeostorePriceRangeProtoUnits.PER_CENTIMETER:
            return per_centimeter()
        if self is GeostorePriceRangeProtoUnits.PER_METER:
            return per_meter()
        if self is GeostorePriceRangeProtoUnits.PER_KILOMETER:
            return per_kilometer()
        if self is GeostorePriceRangeProtoUnits.PER_MASS_UNIT:
            return per_mass_unit()
        if self is GeostorePriceRangeProtoUnits.PER_GRAM:
            return per_gram()
        if self is GeostorePriceRangeProtoUnits.PER_KILOGRAM:
            return per_kilogram()
        if self is GeostorePriceRangeProtoUnits.PER_OUNCE:
            return per_ounce()
        if self is GeostorePriceRangeProtoUnits.PER_POUND:
            return per_pound()
