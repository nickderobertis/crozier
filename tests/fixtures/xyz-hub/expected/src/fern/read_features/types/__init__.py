



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_feature_request_context import GetFeatureRequestContext
    from .get_features_by_b_box_request_clustering import GetFeaturesByBBoxRequestClustering
    from .get_features_by_b_box_request_context import GetFeaturesByBBoxRequestContext
    from .get_features_by_b_box_request_tweaks import GetFeaturesByBBoxRequestTweaks
    from .get_features_by_spatial_post_request_context import GetFeaturesBySpatialPostRequestContext
    from .get_features_by_spatial_request_context import GetFeaturesBySpatialRequestContext
    from .get_features_by_tile_request_clustering import GetFeaturesByTileRequestClustering
    from .get_features_by_tile_request_context import GetFeaturesByTileRequestContext
    from .get_features_by_tile_request_mode import GetFeaturesByTileRequestMode
    from .get_features_by_tile_request_tweaks import GetFeaturesByTileRequestTweaks
    from .get_features_by_tile_request_type import GetFeaturesByTileRequestType
    from .get_features_by_tile_request_viz_sampling import GetFeaturesByTileRequestVizSampling
    from .get_features_request_context import GetFeaturesRequestContext
    from .get_statistics_request_context import GetStatisticsRequestContext
    from .iterate_features_request_context import IterateFeaturesRequestContext
    from .search_for_features_request_context import SearchForFeaturesRequestContext
_dynamic_imports: typing.Dict[str, str] = {
    "GetFeatureRequestContext": ".get_feature_request_context",
    "GetFeaturesByBBoxRequestClustering": ".get_features_by_b_box_request_clustering",
    "GetFeaturesByBBoxRequestContext": ".get_features_by_b_box_request_context",
    "GetFeaturesByBBoxRequestTweaks": ".get_features_by_b_box_request_tweaks",
    "GetFeaturesBySpatialPostRequestContext": ".get_features_by_spatial_post_request_context",
    "GetFeaturesBySpatialRequestContext": ".get_features_by_spatial_request_context",
    "GetFeaturesByTileRequestClustering": ".get_features_by_tile_request_clustering",
    "GetFeaturesByTileRequestContext": ".get_features_by_tile_request_context",
    "GetFeaturesByTileRequestMode": ".get_features_by_tile_request_mode",
    "GetFeaturesByTileRequestTweaks": ".get_features_by_tile_request_tweaks",
    "GetFeaturesByTileRequestType": ".get_features_by_tile_request_type",
    "GetFeaturesByTileRequestVizSampling": ".get_features_by_tile_request_viz_sampling",
    "GetFeaturesRequestContext": ".get_features_request_context",
    "GetStatisticsRequestContext": ".get_statistics_request_context",
    "IterateFeaturesRequestContext": ".iterate_features_request_context",
    "SearchForFeaturesRequestContext": ".search_for_features_request_context",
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
    "GetFeatureRequestContext",
    "GetFeaturesByBBoxRequestClustering",
    "GetFeaturesByBBoxRequestContext",
    "GetFeaturesByBBoxRequestTweaks",
    "GetFeaturesBySpatialPostRequestContext",
    "GetFeaturesBySpatialRequestContext",
    "GetFeaturesByTileRequestClustering",
    "GetFeaturesByTileRequestContext",
    "GetFeaturesByTileRequestMode",
    "GetFeaturesByTileRequestTweaks",
    "GetFeaturesByTileRequestType",
    "GetFeaturesByTileRequestVizSampling",
    "GetFeaturesRequestContext",
    "GetStatisticsRequestContext",
    "IterateFeaturesRequestContext",
    "SearchForFeaturesRequestContext",
]
