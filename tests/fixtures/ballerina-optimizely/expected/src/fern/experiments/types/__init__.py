



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_experiment_request_action import CreateExperimentRequestAction
    from .experiment_update_whitelist_item import ExperimentUpdateWhitelistItem
    from .get_experiment_results_csv_request_browser import GetExperimentResultsCsvRequestBrowser
    from .get_experiment_results_csv_request_device import GetExperimentResultsCsvRequestDevice
    from .get_experiment_results_csv_request_source import GetExperimentResultsCsvRequestSource
    from .get_experiment_results_request_browser import GetExperimentResultsRequestBrowser
    from .get_experiment_results_request_device import GetExperimentResultsRequestDevice
    from .get_experiment_results_request_source import GetExperimentResultsRequestSource
    from .get_experiment_timeseries_request_browser import GetExperimentTimeseriesRequestBrowser
    from .get_experiment_timeseries_request_device import GetExperimentTimeseriesRequestDevice
    from .get_experiment_timeseries_request_source import GetExperimentTimeseriesRequestSource
    from .update_experiment_request_action import UpdateExperimentRequestAction
_dynamic_imports: typing.Dict[str, str] = {
    "CreateExperimentRequestAction": ".create_experiment_request_action",
    "ExperimentUpdateWhitelistItem": ".experiment_update_whitelist_item",
    "GetExperimentResultsCsvRequestBrowser": ".get_experiment_results_csv_request_browser",
    "GetExperimentResultsCsvRequestDevice": ".get_experiment_results_csv_request_device",
    "GetExperimentResultsCsvRequestSource": ".get_experiment_results_csv_request_source",
    "GetExperimentResultsRequestBrowser": ".get_experiment_results_request_browser",
    "GetExperimentResultsRequestDevice": ".get_experiment_results_request_device",
    "GetExperimentResultsRequestSource": ".get_experiment_results_request_source",
    "GetExperimentTimeseriesRequestBrowser": ".get_experiment_timeseries_request_browser",
    "GetExperimentTimeseriesRequestDevice": ".get_experiment_timeseries_request_device",
    "GetExperimentTimeseriesRequestSource": ".get_experiment_timeseries_request_source",
    "UpdateExperimentRequestAction": ".update_experiment_request_action",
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
    "CreateExperimentRequestAction",
    "ExperimentUpdateWhitelistItem",
    "GetExperimentResultsCsvRequestBrowser",
    "GetExperimentResultsCsvRequestDevice",
    "GetExperimentResultsCsvRequestSource",
    "GetExperimentResultsRequestBrowser",
    "GetExperimentResultsRequestDevice",
    "GetExperimentResultsRequestSource",
    "GetExperimentTimeseriesRequestBrowser",
    "GetExperimentTimeseriesRequestDevice",
    "GetExperimentTimeseriesRequestSource",
    "UpdateExperimentRequestAction",
]
