

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .branch_restriction_policy_apps_item import BranchRestrictionPolicyAppsItem
from .branch_restriction_policy_teams_item import BranchRestrictionPolicyTeamsItem
from .branch_restriction_policy_users_item import BranchRestrictionPolicyUsersItem


class BranchRestrictionPolicy(UniversalBaseModel):
    """
    Branch Restriction Policy
    """

    url: str
    users_url: str
    teams_url: str
    apps_url: str
    users: typing.List[BranchRestrictionPolicyUsersItem]
    teams: typing.List[BranchRestrictionPolicyTeamsItem]
    apps: typing.List[BranchRestrictionPolicyAppsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
