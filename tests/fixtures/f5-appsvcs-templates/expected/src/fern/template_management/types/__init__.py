



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_fast_template_sets_request import PostFastTemplateSetsRequest
    from .post_fast_template_sets_request_git_hub_repo import PostFastTemplateSetsRequestGitHubRepo
    from .post_fast_template_sets_request_git_lab_repo import PostFastTemplateSetsRequestGitLabRepo
    from .post_fast_template_sets_request_zero import PostFastTemplateSetsRequestZero
    from .put_fast_template_sets_request import PutFastTemplateSetsRequest
    from .put_fast_template_sets_request_git_hub_repo import PutFastTemplateSetsRequestGitHubRepo
    from .put_fast_template_sets_request_git_lab_repo import PutFastTemplateSetsRequestGitLabRepo
    from .put_fast_template_sets_request_zero import PutFastTemplateSetsRequestZero
_dynamic_imports: typing.Dict[str, str] = {
    "PostFastTemplateSetsRequest": ".post_fast_template_sets_request",
    "PostFastTemplateSetsRequestGitHubRepo": ".post_fast_template_sets_request_git_hub_repo",
    "PostFastTemplateSetsRequestGitLabRepo": ".post_fast_template_sets_request_git_lab_repo",
    "PostFastTemplateSetsRequestZero": ".post_fast_template_sets_request_zero",
    "PutFastTemplateSetsRequest": ".put_fast_template_sets_request",
    "PutFastTemplateSetsRequestGitHubRepo": ".put_fast_template_sets_request_git_hub_repo",
    "PutFastTemplateSetsRequestGitLabRepo": ".put_fast_template_sets_request_git_lab_repo",
    "PutFastTemplateSetsRequestZero": ".put_fast_template_sets_request_zero",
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
    "PostFastTemplateSetsRequest",
    "PostFastTemplateSetsRequestGitHubRepo",
    "PostFastTemplateSetsRequestGitLabRepo",
    "PostFastTemplateSetsRequestZero",
    "PutFastTemplateSetsRequest",
    "PutFastTemplateSetsRequestGitHubRepo",
    "PutFastTemplateSetsRequestGitLabRepo",
    "PutFastTemplateSetsRequestZero",
]
