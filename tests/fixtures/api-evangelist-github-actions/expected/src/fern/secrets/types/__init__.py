



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_or_update_org_secret_request_visibility import CreateOrUpdateOrgSecretRequestVisibility
    from .list_org_secrets_response import ListOrgSecretsResponse
    from .list_repo_org_secrets_response import ListRepoOrgSecretsResponse
    from .list_repo_secrets_response import ListRepoSecretsResponse
    from .list_selected_repos_for_org_secret_response import ListSelectedReposForOrgSecretResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateOrUpdateOrgSecretRequestVisibility": ".create_or_update_org_secret_request_visibility",
    "ListOrgSecretsResponse": ".list_org_secrets_response",
    "ListRepoOrgSecretsResponse": ".list_repo_org_secrets_response",
    "ListRepoSecretsResponse": ".list_repo_secrets_response",
    "ListSelectedReposForOrgSecretResponse": ".list_selected_repos_for_org_secret_response",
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
    "CreateOrUpdateOrgSecretRequestVisibility",
    "ListOrgSecretsResponse",
    "ListRepoOrgSecretsResponse",
    "ListRepoSecretsResponse",
    "ListSelectedReposForOrgSecretResponse",
]
