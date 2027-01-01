



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_feature_request_context import DeleteFeatureRequestContext
    from .delete_features_request_context import DeleteFeaturesRequestContext
    from .post_features_request_context import PostFeaturesRequestContext
    from .post_features_request_cr import PostFeaturesRequestCr
    from .post_features_request_e import PostFeaturesRequestE
    from .post_features_request_ne import PostFeaturesRequestNe
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteFeatureRequestContext": ".delete_feature_request_context",
    "DeleteFeaturesRequestContext": ".delete_features_request_context",
    "PostFeaturesRequestContext": ".post_features_request_context",
    "PostFeaturesRequestCr": ".post_features_request_cr",
    "PostFeaturesRequestE": ".post_features_request_e",
    "PostFeaturesRequestNe": ".post_features_request_ne",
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
    "DeleteFeatureRequestContext",
    "DeleteFeaturesRequestContext",
    "PostFeaturesRequestContext",
    "PostFeaturesRequestCr",
    "PostFeaturesRequestE",
    "PostFeaturesRequestNe",
]
