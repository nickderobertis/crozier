



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .interaction_service_list_watched_posts_request_filter_expr_type import (
        InteractionServiceListWatchedPostsRequestFilterExprType,
    )
    from .interaction_service_v1get_counts_request_metrics_item import InteractionServiceV1GetCountsRequestMetricsItem
    from .interaction_service_v1get_counts_request_target_type import InteractionServiceV1GetCountsRequestTargetType
    from .interaction_service_v1get_interaction_status_request_target_type import (
        InteractionServiceV1GetInteractionStatusRequestTargetType,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "InteractionServiceListWatchedPostsRequestFilterExprType": ".interaction_service_list_watched_posts_request_filter_expr_type",
    "InteractionServiceV1GetCountsRequestMetricsItem": ".interaction_service_v1get_counts_request_metrics_item",
    "InteractionServiceV1GetCountsRequestTargetType": ".interaction_service_v1get_counts_request_target_type",
    "InteractionServiceV1GetInteractionStatusRequestTargetType": ".interaction_service_v1get_interaction_status_request_target_type",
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
    "InteractionServiceListWatchedPostsRequestFilterExprType",
    "InteractionServiceV1GetCountsRequestMetricsItem",
    "InteractionServiceV1GetCountsRequestTargetType",
    "InteractionServiceV1GetInteractionStatusRequestTargetType",
]
