

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDialogManagerLocalResultDistanceUnits(enum.StrEnum):
    """
    The standard units of the location where the user is based (not their current location). For example, miles for a user from the US, kilometers for the UK. A US user currently in the UK should have units read in miles.
    """

    UNIT_UNKNOWN = "UNIT_UNKNOWN"
    UNIT_NONE = "UNIT_NONE"
    UNIT_DEGREES = "UNIT_DEGREES"
    UNIT_DEGREES_CELSIUS = "UNIT_DEGREES_CELSIUS"
    UNIT_DEGREES_FAHRENHEIT = "UNIT_DEGREES_FAHRENHEIT"
    UNIT_DEGREES_KELVIN = "UNIT_DEGREES_KELVIN"
    UNIT_MILLISECONDS = "UNIT_MILLISECONDS"
    UNIT_SECONDS = "UNIT_SECONDS"
    UNIT_MINUTES = "UNIT_MINUTES"
    UNIT_HOURS = "UNIT_HOURS"
    UNIT_DAYS = "UNIT_DAYS"
    UNIT_MILLIMETERS = "UNIT_MILLIMETERS"
    UNIT_CENTIMETERS = "UNIT_CENTIMETERS"
    UNIT_METERS = "UNIT_METERS"
    UNIT_YARDS = "UNIT_YARDS"
    UNIT_KILOMETERS = "UNIT_KILOMETERS"
    UNIT_MILES = "UNIT_MILES"
    UNIT_SCANDINAVIAN_MILES = "UNIT_SCANDINAVIAN_MILES"
    UNIT_METERS_PER_SECOND = "UNIT_METERS_PER_SECOND"
    UNIT_KILOMETERS_PER_HOUR = "UNIT_KILOMETERS_PER_HOUR"
    UNIT_MILES_PER_HOUR = "UNIT_MILES_PER_HOUR"
    UNIT_PERCENT = "UNIT_PERCENT"
    UNIT_FEET = "UNIT_FEET"
    UNIT_INCHES = "UNIT_INCHES"
    UNIT_HOURS_MINUTES_SECONDS = "UNIT_HOURS_MINUTES_SECONDS"
    UNIT_HOURS_MINUTES = "UNIT_HOURS_MINUTES"
    UNIT_SPORTS_SCORE = "UNIT_SPORTS_SCORE"
    UNIT_WEEKS = "UNIT_WEEKS"
    UNIT_MONTHS = "UNIT_MONTHS"
    UNIT_YEARS = "UNIT_YEARS"
    UNIT_CALORIES = "UNIT_CALORIES"
    UNIT_DAYS_HOURS_MINUTES_SECONDS = "UNIT_DAYS_HOURS_MINUTES_SECONDS"
    UNIT_WEEKS_DAYS_HOURS_MINUTES_SECONDS = "UNIT_WEEKS_DAYS_HOURS_MINUTES_SECONDS"
    UNIT_ACRES = "UNIT_ACRES"
    UNIT_SQUARE_MILES = "UNIT_SQUARE_MILES"
    UNIT_HECTARES = "UNIT_HECTARES"
    UNIT_SQUARE_KILOMETERS = "UNIT_SQUARE_KILOMETERS"
    UNIT_SQUARE_CENTIMETERS = "UNIT_SQUARE_CENTIMETERS"
    UNIT_BAR = "UNIT_BAR"
    UNIT_KILOPASCAL = "UNIT_KILOPASCAL"
    UNIT_PSI = "UNIT_PSI"
    UNIT_POUND = "UNIT_POUND"
    UNIT_KILOGRAM = "UNIT_KILOGRAM"
    UNIT_SHORT_TON = "UNIT_SHORT_TON"
    UNIT_LONG_TON = "UNIT_LONG_TON"
    UNIT_METRIC_TON = "UNIT_METRIC_TON"
    UNIT_OUNCE = "UNIT_OUNCE"
    UNIT_GRAM = "UNIT_GRAM"

    def visit(
        self,
        unit_unknown: typing.Callable[[], T_Result],
        unit_none: typing.Callable[[], T_Result],
        unit_degrees: typing.Callable[[], T_Result],
        unit_degrees_celsius: typing.Callable[[], T_Result],
        unit_degrees_fahrenheit: typing.Callable[[], T_Result],
        unit_degrees_kelvin: typing.Callable[[], T_Result],
        unit_milliseconds: typing.Callable[[], T_Result],
        unit_seconds: typing.Callable[[], T_Result],
        unit_minutes: typing.Callable[[], T_Result],
        unit_hours: typing.Callable[[], T_Result],
        unit_days: typing.Callable[[], T_Result],
        unit_millimeters: typing.Callable[[], T_Result],
        unit_centimeters: typing.Callable[[], T_Result],
        unit_meters: typing.Callable[[], T_Result],
        unit_yards: typing.Callable[[], T_Result],
        unit_kilometers: typing.Callable[[], T_Result],
        unit_miles: typing.Callable[[], T_Result],
        unit_scandinavian_miles: typing.Callable[[], T_Result],
        unit_meters_per_second: typing.Callable[[], T_Result],
        unit_kilometers_per_hour: typing.Callable[[], T_Result],
        unit_miles_per_hour: typing.Callable[[], T_Result],
        unit_percent: typing.Callable[[], T_Result],
        unit_feet: typing.Callable[[], T_Result],
        unit_inches: typing.Callable[[], T_Result],
        unit_hours_minutes_seconds: typing.Callable[[], T_Result],
        unit_hours_minutes: typing.Callable[[], T_Result],
        unit_sports_score: typing.Callable[[], T_Result],
        unit_weeks: typing.Callable[[], T_Result],
        unit_months: typing.Callable[[], T_Result],
        unit_years: typing.Callable[[], T_Result],
        unit_calories: typing.Callable[[], T_Result],
        unit_days_hours_minutes_seconds: typing.Callable[[], T_Result],
        unit_weeks_days_hours_minutes_seconds: typing.Callable[[], T_Result],
        unit_acres: typing.Callable[[], T_Result],
        unit_square_miles: typing.Callable[[], T_Result],
        unit_hectares: typing.Callable[[], T_Result],
        unit_square_kilometers: typing.Callable[[], T_Result],
        unit_square_centimeters: typing.Callable[[], T_Result],
        unit_bar: typing.Callable[[], T_Result],
        unit_kilopascal: typing.Callable[[], T_Result],
        unit_psi: typing.Callable[[], T_Result],
        unit_pound: typing.Callable[[], T_Result],
        unit_kilogram: typing.Callable[[], T_Result],
        unit_short_ton: typing.Callable[[], T_Result],
        unit_long_ton: typing.Callable[[], T_Result],
        unit_metric_ton: typing.Callable[[], T_Result],
        unit_ounce: typing.Callable[[], T_Result],
        unit_gram: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_UNKNOWN:
            return unit_unknown()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_NONE:
            return unit_none()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_DEGREES:
            return unit_degrees()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_DEGREES_CELSIUS:
            return unit_degrees_celsius()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_DEGREES_FAHRENHEIT:
            return unit_degrees_fahrenheit()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_DEGREES_KELVIN:
            return unit_degrees_kelvin()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_MILLISECONDS:
            return unit_milliseconds()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_SECONDS:
            return unit_seconds()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_MINUTES:
            return unit_minutes()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_HOURS:
            return unit_hours()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_DAYS:
            return unit_days()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_MILLIMETERS:
            return unit_millimeters()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_CENTIMETERS:
            return unit_centimeters()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_METERS:
            return unit_meters()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_YARDS:
            return unit_yards()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_KILOMETERS:
            return unit_kilometers()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_MILES:
            return unit_miles()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_SCANDINAVIAN_MILES:
            return unit_scandinavian_miles()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_METERS_PER_SECOND:
            return unit_meters_per_second()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_KILOMETERS_PER_HOUR:
            return unit_kilometers_per_hour()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_MILES_PER_HOUR:
            return unit_miles_per_hour()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_PERCENT:
            return unit_percent()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_FEET:
            return unit_feet()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_INCHES:
            return unit_inches()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_HOURS_MINUTES_SECONDS:
            return unit_hours_minutes_seconds()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_HOURS_MINUTES:
            return unit_hours_minutes()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_SPORTS_SCORE:
            return unit_sports_score()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_WEEKS:
            return unit_weeks()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_MONTHS:
            return unit_months()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_YEARS:
            return unit_years()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_CALORIES:
            return unit_calories()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_DAYS_HOURS_MINUTES_SECONDS:
            return unit_days_hours_minutes_seconds()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_WEEKS_DAYS_HOURS_MINUTES_SECONDS:
            return unit_weeks_days_hours_minutes_seconds()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_ACRES:
            return unit_acres()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_SQUARE_MILES:
            return unit_square_miles()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_HECTARES:
            return unit_hectares()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_SQUARE_KILOMETERS:
            return unit_square_kilometers()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_SQUARE_CENTIMETERS:
            return unit_square_centimeters()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_BAR:
            return unit_bar()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_KILOPASCAL:
            return unit_kilopascal()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_PSI:
            return unit_psi()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_POUND:
            return unit_pound()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_KILOGRAM:
            return unit_kilogram()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_SHORT_TON:
            return unit_short_ton()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_LONG_TON:
            return unit_long_ton()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_METRIC_TON:
            return unit_metric_ton()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_OUNCE:
            return unit_ounce()
        if self is QualityDialogManagerLocalResultDistanceUnits.UNIT_GRAM:
            return unit_gram()
