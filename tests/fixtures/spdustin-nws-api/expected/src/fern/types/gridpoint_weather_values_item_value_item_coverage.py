

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointWeatherValuesItemValueItemCoverage(enum.StrEnum):
    AREAS = "areas"
    BRIEF = "brief"
    CHANCE = "chance"
    DEFINITE = "definite"
    FEW = "few"
    FREQUENT = "frequent"
    INTERMITTENT = "intermittent"
    ISOLATED = "isolated"
    LIKELY = "likely"
    NUMEROUS = "numerous"
    OCCASIONAL = "occasional"
    PATCHY = "patchy"
    PERIODS = "periods"
    SCATTERED = "scattered"
    SLIGHT_CHANCE = "slight_chance"
    WIDESPREAD = "widespread"

    def visit(
        self,
        areas: typing.Callable[[], T_Result],
        brief: typing.Callable[[], T_Result],
        chance: typing.Callable[[], T_Result],
        definite: typing.Callable[[], T_Result],
        few: typing.Callable[[], T_Result],
        frequent: typing.Callable[[], T_Result],
        intermittent: typing.Callable[[], T_Result],
        isolated: typing.Callable[[], T_Result],
        likely: typing.Callable[[], T_Result],
        numerous: typing.Callable[[], T_Result],
        occasional: typing.Callable[[], T_Result],
        patchy: typing.Callable[[], T_Result],
        periods: typing.Callable[[], T_Result],
        scattered: typing.Callable[[], T_Result],
        slight_chance: typing.Callable[[], T_Result],
        widespread: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GridpointWeatherValuesItemValueItemCoverage.AREAS:
            return areas()
        if self is GridpointWeatherValuesItemValueItemCoverage.BRIEF:
            return brief()
        if self is GridpointWeatherValuesItemValueItemCoverage.CHANCE:
            return chance()
        if self is GridpointWeatherValuesItemValueItemCoverage.DEFINITE:
            return definite()
        if self is GridpointWeatherValuesItemValueItemCoverage.FEW:
            return few()
        if self is GridpointWeatherValuesItemValueItemCoverage.FREQUENT:
            return frequent()
        if self is GridpointWeatherValuesItemValueItemCoverage.INTERMITTENT:
            return intermittent()
        if self is GridpointWeatherValuesItemValueItemCoverage.ISOLATED:
            return isolated()
        if self is GridpointWeatherValuesItemValueItemCoverage.LIKELY:
            return likely()
        if self is GridpointWeatherValuesItemValueItemCoverage.NUMEROUS:
            return numerous()
        if self is GridpointWeatherValuesItemValueItemCoverage.OCCASIONAL:
            return occasional()
        if self is GridpointWeatherValuesItemValueItemCoverage.PATCHY:
            return patchy()
        if self is GridpointWeatherValuesItemValueItemCoverage.PERIODS:
            return periods()
        if self is GridpointWeatherValuesItemValueItemCoverage.SCATTERED:
            return scattered()
        if self is GridpointWeatherValuesItemValueItemCoverage.SLIGHT_CHANCE:
            return slight_chance()
        if self is GridpointWeatherValuesItemValueItemCoverage.WIDESPREAD:
            return widespread()
