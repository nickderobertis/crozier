



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_analytics_alerts_aggregate_request_dimension import GetAnalyticsAlertsAggregateRequestDimension
    from .get_analytics_alerts_aggregate_response import GetAnalyticsAlertsAggregateResponse
    from .get_analytics_alerts_time_series_request_dimension import GetAnalyticsAlertsTimeSeriesRequestDimension
    from .get_analytics_alerts_time_series_request_time_unit import GetAnalyticsAlertsTimeSeriesRequestTimeUnit
    from .get_analytics_alerts_time_series_response import GetAnalyticsAlertsTimeSeriesResponse
    from .get_analytics_dimensions_request_dimension_item import GetAnalyticsDimensionsRequestDimensionItem
    from .get_analytics_messages_time_series_request_dimension import GetAnalyticsMessagesTimeSeriesRequestDimension
    from .get_analytics_messages_time_series_request_time_unit import GetAnalyticsMessagesTimeSeriesRequestTimeUnit
    from .get_analytics_messages_time_series_response import GetAnalyticsMessagesTimeSeriesResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetAnalyticsAlertsAggregateRequestDimension": ".get_analytics_alerts_aggregate_request_dimension",
    "GetAnalyticsAlertsAggregateResponse": ".get_analytics_alerts_aggregate_response",
    "GetAnalyticsAlertsTimeSeriesRequestDimension": ".get_analytics_alerts_time_series_request_dimension",
    "GetAnalyticsAlertsTimeSeriesRequestTimeUnit": ".get_analytics_alerts_time_series_request_time_unit",
    "GetAnalyticsAlertsTimeSeriesResponse": ".get_analytics_alerts_time_series_response",
    "GetAnalyticsDimensionsRequestDimensionItem": ".get_analytics_dimensions_request_dimension_item",
    "GetAnalyticsMessagesTimeSeriesRequestDimension": ".get_analytics_messages_time_series_request_dimension",
    "GetAnalyticsMessagesTimeSeriesRequestTimeUnit": ".get_analytics_messages_time_series_request_time_unit",
    "GetAnalyticsMessagesTimeSeriesResponse": ".get_analytics_messages_time_series_response",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "GetAnalyticsAlertsAggregateRequestDimension",
    "GetAnalyticsAlertsAggregateResponse",
    "GetAnalyticsAlertsTimeSeriesRequestDimension",
    "GetAnalyticsAlertsTimeSeriesRequestTimeUnit",
    "GetAnalyticsAlertsTimeSeriesResponse",
    "GetAnalyticsDimensionsRequestDimensionItem",
    "GetAnalyticsMessagesTimeSeriesRequestDimension",
    "GetAnalyticsMessagesTimeSeriesRequestTimeUnit",
    "GetAnalyticsMessagesTimeSeriesResponse",
]
