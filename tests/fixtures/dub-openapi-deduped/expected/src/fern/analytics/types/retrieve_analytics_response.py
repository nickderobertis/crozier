

import typing

from ...types.analytics_browsers import AnalyticsBrowsers
from ...types.analytics_cities import AnalyticsCities
from ...types.analytics_continents import AnalyticsContinents
from ...types.analytics_count import AnalyticsCount
from ...types.analytics_countries import AnalyticsCountries
from ...types.analytics_devices import AnalyticsDevices
from ...types.analytics_os import AnalyticsOs
from ...types.analytics_referer_urls import AnalyticsRefererUrls
from ...types.analytics_referers import AnalyticsReferers
from ...types.analytics_timeseries import AnalyticsTimeseries
from ...types.analytics_top_links import AnalyticsTopLinks
from ...types.analytics_top_urls import AnalyticsTopUrls
from ...types.analytics_triggers import AnalyticsTriggers

RetrieveAnalyticsResponse = typing.Union[
    AnalyticsCount,
    typing.List[AnalyticsTimeseries],
    typing.List[AnalyticsContinents],
    typing.List[AnalyticsCountries],
    typing.List[AnalyticsCities],
    typing.List[AnalyticsDevices],
    typing.List[AnalyticsBrowsers],
    typing.List[AnalyticsOs],
    typing.List[AnalyticsTriggers],
    typing.List[AnalyticsReferers],
    typing.List[AnalyticsRefererUrls],
    typing.List[AnalyticsTopLinks],
    typing.List[AnalyticsTopUrls],
]
