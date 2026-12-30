

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_branch_protection_request_required_status_checks_checks_item import (
    UpdateBranchProtectionRequestRequiredStatusChecksChecksItem,
)


class UpdateBranchProtectionRequestRequiredStatusChecks(UniversalBaseModel):
    """
    Require status checks to pass before merging. Set to `null` to disable.
    """

    strict: bool = pydantic.Field()
    """
    Require branches to be up to date before merging.
    """

    contexts: typing.List[str] = pydantic.Field()
    """
    **Deprecated**: The list of status checks to require in order to merge into this branch. If any of these checks have recently been set by a particular GitHub App, they will be required to come from that app in future for the branch to merge. Use `checks` instead of `contexts` for more fine-grained control.
    """

    checks: typing.Optional[typing.List[UpdateBranchProtectionRequestRequiredStatusChecksChecksItem]] = pydantic.Field(
        default=None
    )
    """
    The list of status checks to require in order to merge into this branch.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
