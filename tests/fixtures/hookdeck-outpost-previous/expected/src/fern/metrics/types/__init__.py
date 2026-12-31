



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_attempt_metrics_request_filters_manual import GetAttemptMetricsRequestFiltersManual
    from .get_attempt_metrics_request_measures import GetAttemptMetricsRequestMeasures
    from .get_attempt_metrics_request_measures_one_item import GetAttemptMetricsRequestMeasuresOneItem
    from .get_attempt_metrics_request_measures_zero import GetAttemptMetricsRequestMeasuresZero
    from .get_attempt_metrics_request_time import GetAttemptMetricsRequestTime
    from .get_event_metrics_request_measures import GetEventMetricsRequestMeasures
    from .get_event_metrics_request_measures_one_item import GetEventMetricsRequestMeasuresOneItem
    from .get_event_metrics_request_measures_zero import GetEventMetricsRequestMeasuresZero
    from .get_event_metrics_request_time import GetEventMetricsRequestTime
_dynamic_imports: typing.Dict[str, str] = {
    "GetAttemptMetricsRequestFiltersManual": ".get_attempt_metrics_request_filters_manual",
    "GetAttemptMetricsRequestMeasures": ".get_attempt_metrics_request_measures",
    "GetAttemptMetricsRequestMeasuresOneItem": ".get_attempt_metrics_request_measures_one_item",
    "GetAttemptMetricsRequestMeasuresZero": ".get_attempt_metrics_request_measures_zero",
    "GetAttemptMetricsRequestTime": ".get_attempt_metrics_request_time",
    "GetEventMetricsRequestMeasures": ".get_event_metrics_request_measures",
    "GetEventMetricsRequestMeasuresOneItem": ".get_event_metrics_request_measures_one_item",
    "GetEventMetricsRequestMeasuresZero": ".get_event_metrics_request_measures_zero",
    "GetEventMetricsRequestTime": ".get_event_metrics_request_time",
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
    "GetAttemptMetricsRequestFiltersManual",
    "GetAttemptMetricsRequestMeasures",
    "GetAttemptMetricsRequestMeasuresOneItem",
    "GetAttemptMetricsRequestMeasuresZero",
    "GetAttemptMetricsRequestTime",
    "GetEventMetricsRequestMeasures",
    "GetEventMetricsRequestMeasuresOneItem",
    "GetEventMetricsRequestMeasuresZero",
    "GetEventMetricsRequestTime",
]
