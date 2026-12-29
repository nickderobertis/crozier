



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .update_branch_protection_request_required_pull_request_reviews import (
        UpdateBranchProtectionRequestRequiredPullRequestReviews,
    )
    from .update_branch_protection_request_required_pull_request_reviews_bypass_pull_request_allowances import (
        UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances,
    )
    from .update_branch_protection_request_required_pull_request_reviews_dismissal_restrictions import (
        UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions,
    )
    from .update_branch_protection_request_required_status_checks import (
        UpdateBranchProtectionRequestRequiredStatusChecks,
    )
    from .update_branch_protection_request_required_status_checks_checks_item import (
        UpdateBranchProtectionRequestRequiredStatusChecksChecksItem,
    )
    from .update_branch_protection_request_restrictions import UpdateBranchProtectionRequestRestrictions
_dynamic_imports: typing.Dict[str, str] = {
    "UpdateBranchProtectionRequestRequiredPullRequestReviews": ".update_branch_protection_request_required_pull_request_reviews",
    "UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances": ".update_branch_protection_request_required_pull_request_reviews_bypass_pull_request_allowances",
    "UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions": ".update_branch_protection_request_required_pull_request_reviews_dismissal_restrictions",
    "UpdateBranchProtectionRequestRequiredStatusChecks": ".update_branch_protection_request_required_status_checks",
    "UpdateBranchProtectionRequestRequiredStatusChecksChecksItem": ".update_branch_protection_request_required_status_checks_checks_item",
    "UpdateBranchProtectionRequestRestrictions": ".update_branch_protection_request_restrictions",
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
    "UpdateBranchProtectionRequestRequiredPullRequestReviews",
    "UpdateBranchProtectionRequestRequiredPullRequestReviewsBypassPullRequestAllowances",
    "UpdateBranchProtectionRequestRequiredPullRequestReviewsDismissalRestrictions",
    "UpdateBranchProtectionRequestRequiredStatusChecks",
    "UpdateBranchProtectionRequestRequiredStatusChecksChecksItem",
    "UpdateBranchProtectionRequestRestrictions",
]
