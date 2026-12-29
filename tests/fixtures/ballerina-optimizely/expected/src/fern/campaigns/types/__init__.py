



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_campaign_request_action import CreateCampaignRequestAction
    from .get_campaign_results_csv_request_browser import GetCampaignResultsCsvRequestBrowser
    from .get_campaign_results_csv_request_device import GetCampaignResultsCsvRequestDevice
    from .get_campaign_results_csv_request_source import GetCampaignResultsCsvRequestSource
    from .get_campaign_results_request_browser import GetCampaignResultsRequestBrowser
    from .get_campaign_results_request_device import GetCampaignResultsRequestDevice
    from .get_campaign_results_request_source import GetCampaignResultsRequestSource
    from .update_campaign_request_action import UpdateCampaignRequestAction
_dynamic_imports: typing.Dict[str, str] = {
    "CreateCampaignRequestAction": ".create_campaign_request_action",
    "GetCampaignResultsCsvRequestBrowser": ".get_campaign_results_csv_request_browser",
    "GetCampaignResultsCsvRequestDevice": ".get_campaign_results_csv_request_device",
    "GetCampaignResultsCsvRequestSource": ".get_campaign_results_csv_request_source",
    "GetCampaignResultsRequestBrowser": ".get_campaign_results_request_browser",
    "GetCampaignResultsRequestDevice": ".get_campaign_results_request_device",
    "GetCampaignResultsRequestSource": ".get_campaign_results_request_source",
    "UpdateCampaignRequestAction": ".update_campaign_request_action",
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
    "CreateCampaignRequestAction",
    "GetCampaignResultsCsvRequestBrowser",
    "GetCampaignResultsCsvRequestDevice",
    "GetCampaignResultsCsvRequestSource",
    "GetCampaignResultsRequestBrowser",
    "GetCampaignResultsRequestDevice",
    "GetCampaignResultsRequestSource",
    "UpdateCampaignRequestAction",
]
