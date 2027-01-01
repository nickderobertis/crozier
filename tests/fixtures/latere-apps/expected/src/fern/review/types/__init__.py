



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .decide_report_request_action import DecideReportRequestAction
    from .decide_report_request_ground import DecideReportRequestGround
    from .decision_ground import DecisionGround
    from .decision_outcome import DecisionOutcome
    from .decision_reason import DecisionReason
    from .list_listings_request_state import ListListingsRequestState
    from .list_listings_response import ListListingsResponse
    from .list_reports_request_state import ListReportsRequestState
    from .list_reports_response import ListReportsResponse
    from .lookup_app_response import LookupAppResponse
    from .put_gallery_ranking_request_algorithm import PutGalleryRankingRequestAlgorithm
_dynamic_imports: typing.Dict[str, str] = {
    "DecideReportRequestAction": ".decide_report_request_action",
    "DecideReportRequestGround": ".decide_report_request_ground",
    "DecisionGround": ".decision_ground",
    "DecisionOutcome": ".decision_outcome",
    "DecisionReason": ".decision_reason",
    "ListListingsRequestState": ".list_listings_request_state",
    "ListListingsResponse": ".list_listings_response",
    "ListReportsRequestState": ".list_reports_request_state",
    "ListReportsResponse": ".list_reports_response",
    "LookupAppResponse": ".lookup_app_response",
    "PutGalleryRankingRequestAlgorithm": ".put_gallery_ranking_request_algorithm",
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
    "DecideReportRequestAction",
    "DecideReportRequestGround",
    "DecisionGround",
    "DecisionOutcome",
    "DecisionReason",
    "ListListingsRequestState",
    "ListListingsResponse",
    "ListReportsRequestState",
    "ListReportsResponse",
    "LookupAppResponse",
    "PutGalleryRankingRequestAlgorithm",
]
