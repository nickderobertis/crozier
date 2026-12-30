

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetExperimentResultsRequestBrowser(enum.StrEnum):
    FIREFOX = "firefox"
    CHROME = "chrome"
    INTERNET_EXPLORER = "internet_explorer"
    OPERA = "opera"
    SAFARI = "safari"

    def visit(
        self,
        firefox: typing.Callable[[], T_Result],
        chrome: typing.Callable[[], T_Result],
        internet_explorer: typing.Callable[[], T_Result],
        opera: typing.Callable[[], T_Result],
        safari: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetExperimentResultsRequestBrowser.FIREFOX:
            return firefox()
        if self is GetExperimentResultsRequestBrowser.CHROME:
            return chrome()
        if self is GetExperimentResultsRequestBrowser.INTERNET_EXPLORER:
            return internet_explorer()
        if self is GetExperimentResultsRequestBrowser.OPERA:
            return opera()
        if self is GetExperimentResultsRequestBrowser.SAFARI:
            return safari()
