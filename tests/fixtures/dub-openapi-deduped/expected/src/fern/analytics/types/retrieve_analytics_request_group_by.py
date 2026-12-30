

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RetrieveAnalyticsRequestGroupBy(enum.StrEnum):
    """
    The parameter to group the analytics data points by. Defaults to `count` if undefined. Note that `trigger` is deprecated (use `triggers` instead), but kept for backwards compatibility.
    """

    COUNT = "count"
    TIMESERIES = "timeseries"
    CONTINENTS = "continents"
    REGIONS = "regions"
    COUNTRIES = "countries"
    CITIES = "cities"
    DEVICES = "devices"
    BROWSERS = "browsers"
    OS = "os"
    TRIGGER = "trigger"
    TRIGGERS = "triggers"
    REFERERS = "referers"
    REFERER_URLS = "referer_urls"
    TOP_LINKS = "top_links"
    TOP_URLS = "top_urls"

    def visit(
        self,
        count: typing.Callable[[], T_Result],
        timeseries: typing.Callable[[], T_Result],
        continents: typing.Callable[[], T_Result],
        regions: typing.Callable[[], T_Result],
        countries: typing.Callable[[], T_Result],
        cities: typing.Callable[[], T_Result],
        devices: typing.Callable[[], T_Result],
        browsers: typing.Callable[[], T_Result],
        os: typing.Callable[[], T_Result],
        trigger: typing.Callable[[], T_Result],
        triggers: typing.Callable[[], T_Result],
        referers: typing.Callable[[], T_Result],
        referer_urls: typing.Callable[[], T_Result],
        top_links: typing.Callable[[], T_Result],
        top_urls: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RetrieveAnalyticsRequestGroupBy.COUNT:
            return count()
        if self is RetrieveAnalyticsRequestGroupBy.TIMESERIES:
            return timeseries()
        if self is RetrieveAnalyticsRequestGroupBy.CONTINENTS:
            return continents()
        if self is RetrieveAnalyticsRequestGroupBy.REGIONS:
            return regions()
        if self is RetrieveAnalyticsRequestGroupBy.COUNTRIES:
            return countries()
        if self is RetrieveAnalyticsRequestGroupBy.CITIES:
            return cities()
        if self is RetrieveAnalyticsRequestGroupBy.DEVICES:
            return devices()
        if self is RetrieveAnalyticsRequestGroupBy.BROWSERS:
            return browsers()
        if self is RetrieveAnalyticsRequestGroupBy.OS:
            return os()
        if self is RetrieveAnalyticsRequestGroupBy.TRIGGER:
            return trigger()
        if self is RetrieveAnalyticsRequestGroupBy.TRIGGERS:
            return triggers()
        if self is RetrieveAnalyticsRequestGroupBy.REFERERS:
            return referers()
        if self is RetrieveAnalyticsRequestGroupBy.REFERER_URLS:
            return referer_urls()
        if self is RetrieveAnalyticsRequestGroupBy.TOP_LINKS:
            return top_links()
        if self is RetrieveAnalyticsRequestGroupBy.TOP_URLS:
            return top_urls()
