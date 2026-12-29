



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_custom_labels_to_self_hosted_runner_for_repo_response import (
        AddCustomLabelsToSelfHostedRunnerForRepoResponse,
    )
    from .list_labels_for_self_hosted_runner_for_repo_response import ListLabelsForSelfHostedRunnerForRepoResponse
    from .list_self_hosted_runners_for_repo_response import ListSelfHostedRunnersForRepoResponse
    from .remove_all_custom_labels_from_self_hosted_runner_for_repo_response import (
        RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse,
    )
    from .remove_custom_label_from_self_hosted_runner_for_repo_response import (
        RemoveCustomLabelFromSelfHostedRunnerForRepoResponse,
    )
    from .set_custom_labels_for_self_hosted_runner_for_repo_response import (
        SetCustomLabelsForSelfHostedRunnerForRepoResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AddCustomLabelsToSelfHostedRunnerForRepoResponse": ".add_custom_labels_to_self_hosted_runner_for_repo_response",
    "ListLabelsForSelfHostedRunnerForRepoResponse": ".list_labels_for_self_hosted_runner_for_repo_response",
    "ListSelfHostedRunnersForRepoResponse": ".list_self_hosted_runners_for_repo_response",
    "RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse": ".remove_all_custom_labels_from_self_hosted_runner_for_repo_response",
    "RemoveCustomLabelFromSelfHostedRunnerForRepoResponse": ".remove_custom_label_from_self_hosted_runner_for_repo_response",
    "SetCustomLabelsForSelfHostedRunnerForRepoResponse": ".set_custom_labels_for_self_hosted_runner_for_repo_response",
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
    "AddCustomLabelsToSelfHostedRunnerForRepoResponse",
    "ListLabelsForSelfHostedRunnerForRepoResponse",
    "ListSelfHostedRunnersForRepoResponse",
    "RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse",
    "RemoveCustomLabelFromSelfHostedRunnerForRepoResponse",
    "SetCustomLabelsForSelfHostedRunnerForRepoResponse",
]
